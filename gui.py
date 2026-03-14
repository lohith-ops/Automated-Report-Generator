import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import threading

# Import pipeline modules
from data_input import load_data
from data_analysis import compute_statistics
from report_formatting import prepare_summary_text, create_numerical_table, create_categorical_table
from pdf_generation import generate_pdf

class ReportApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # --- Window Setup ---
        self.title("Automated Report Generator")
        self.geometry("600x450")
        
        # Determine default theme based on system, or use dark
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")
        
        # --- UI Variables ---
        self.input_file_path = ctk.StringVar()
        self.output_file_path = ctk.StringVar()
        
        # --- Build Layout ---
        self.build_ui()
        
    def build_ui(self):
        """Constructs the widgets inside the window."""
        
        # Header title
        header_font = ctk.CTkFont(size=24, weight="bold")
        header = ctk.CTkLabel(self, text="Sales Report Generator", font=header_font)
        header.pack(pady=(20, 20))
        
        # --- Input File Section ---
        input_frame = ctk.CTkFrame(self, fg_color="transparent")
        input_frame.pack(fill="x", padx=40, pady=10)
        
        ctk.CTkLabel(input_frame, text="Input Data (.csv, .xlsx):").pack(anchor="w")
        
        input_entry_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        input_entry_frame.pack(fill="x", pady=5)
        
        self.input_entry = ctk.CTkEntry(input_entry_frame, textvariable=self.input_file_path, state="disabled")
        self.input_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        ctk.CTkButton(input_entry_frame, text="Browse", width=80, command=self.browse_input).pack(side="right")
        
        # --- Output File Section ---
        output_frame = ctk.CTkFrame(self, fg_color="transparent")
        output_frame.pack(fill="x", padx=40, pady=10)
        
        ctk.CTkLabel(output_frame, text="Output Destination (.pdf):").pack(anchor="w")
        
        output_entry_frame = ctk.CTkFrame(output_frame, fg_color="transparent")
        output_entry_frame.pack(fill="x", pady=5)
        
        self.output_entry = ctk.CTkEntry(output_entry_frame, textvariable=self.output_file_path, state="disabled")
        self.output_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        ctk.CTkButton(output_entry_frame, text="Save As", width=80, command=self.browse_output).pack(side="right")
        
        # --- Status Log Section ---
        self.status_box = ctk.CTkTextbox(self, height=80, state="disabled")
        self.status_box.pack(fill="x", padx=40, pady=20)
        self.log_status("System ready. Please select input data file.")
        
        # --- Generate Button ---
        self.generate_btn = ctk.CTkButton(
            self, 
            text="Generate Report", 
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            command=self.start_generation_thread
        )
        self.generate_btn.pack(pady=(10, 20))
        
    def log_status(self, text):
        """Append text to the status log area safely."""
        self.status_box.configure(state="normal")
        self.status_box.insert("end", text + "\n")
        self.status_box.see("end")  # Auto-scroll to bottom
        self.status_box.configure(state="disabled")

    def browse_input(self):
        """Opens dialog to select the input CSV/Excel."""
        file_path = filedialog.askopenfilename(
            title="Select Sales Data File",
            filetypes=[("Data Files", "*.csv *.xlsx *.xls"), ("All Files", "*.*")]
        )
        if file_path:
            self.input_file_path.set(file_path)
            
            # Smart default for output path
            directory = os.path.dirname(file_path)
            default_out = os.path.join(directory, "Generated_Report.pdf")
            self.output_file_path.set(default_out)
            
            self.log_status(f"Input selected: {os.path.basename(file_path)}")

    def browse_output(self):
        """Opens dialog to select the output PDF destination."""
        file_path = filedialog.asksaveasfilename(
            title="Save Report As",
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if file_path:
            self.output_file_path.set(file_path)

    def start_generation_thread(self):
        """Starts the generation process in a background thread to keep UI responsive."""
        input_file = self.input_file_path.get()
        output_file = self.output_file_path.get()
        
        if not input_file:
            messagebox.showwarning("Missing Input", "Please select an input data file.")
            return
        if not output_file:
            messagebox.showwarning("Missing Output", "Please select an output destination.")
            return

        self.generate_btn.configure(state="disabled", text="Generating...")
        self.log_status("\n--- Starting generation process ---")
        
        # Run calculation heavy stuff in a background thread
        threading.Thread(target=self.run_pipeline, args=(input_file, output_file), daemon=True).start()

    def run_pipeline(self, input_file, output_file):
        """Executes the actual modular python code imported from our pipeline."""
        try:
            self.after(0, self.log_status, "1. Loading data...")
            with open(input_file, 'rb') as f:
                df = load_data(f, os.path.basename(input_file))
            
            self.after(0, self.log_status, f"2. Analyzing {len(df)} rows...")
            stats = compute_statistics(df)
            
            self.after(0, self.log_status, "3. Formatting report layout...")
            summary_text = prepare_summary_text(stats)
            num_table = create_numerical_table(stats['numerical_summary'])
            cat_table = create_categorical_table(stats['categorical_summary'])
            
            self.after(0, self.log_status, "4. Building PDF document...")
            title = "Automated System Generated Sales Report"
            generate_pdf(title, summary_text, num_table, cat_table, output_file)
            
            self.after(0, self.log_status, "✅ Pipeline completed successfully!")
            
            # Show a pop up dialog confirming finish on main thread
            self.after(0, lambda: messagebox.showinfo(
                "Success", 
                f"Report successfully generated!\n\nSaved to: {output_file}"
            ))
            
        except FileNotFoundError as fnf_err:
            self.after(0, self.log_status, f"❌ Error: {str(fnf_err)}")
            self.after(0, lambda err=fnf_err: messagebox.showerror("File Error", str(err)))
        except ValueError as val_err:
            self.after(0, self.log_status, f"❌ Error: {str(val_err)}")
            self.after(0, lambda err=val_err: messagebox.showerror("Data Error", str(err)))
        except Exception as e:
            self.after(0, self.log_status, f"❌ Unexpected error occurred:\n{str(e)}")
            self.after(0, lambda err=e: messagebox.showerror("System Error", f"An unexpected error occurred:\n\n{str(err)}"))
        finally:
            # Re-enable the button whether it succeeded or failed
            self.after(0, lambda: self.generate_btn.configure(state="normal", text="Generate Report"))

if __name__ == "__main__":
    app = ReportApp()
    app.mainloop()
