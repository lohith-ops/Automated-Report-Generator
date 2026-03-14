from flask import Flask, request, render_template, send_file
import io
import traceback

# Import our modular pipeline
from data_input import load_data
from data_analysis import compute_statistics
from report_formatting import prepare_summary_text, create_numerical_table, create_categorical_table
from pdf_generation import generate_pdf

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    """Renders the main upload page."""
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    """Handles the file upload and returns the generated PDF."""
    if 'file' not in request.files:
        return "No file part in the request", 400
        
    file = request.files['file']
    
    if file.filename == '':
        return "No selected file", 400
        
    try:
        # 1. Load data from the uploaded file stream
        print(f"Processing uploaded file: {file.filename}")
        df = load_data(file, file.filename)
        
        # 2. Analyze data
        stats = compute_statistics(df)
        
        # Extract text modifiers from the web form context if provided
        custom_title = request.form.get('report_title', '').strip()
        custom_desc = request.form.get('report_description', '').strip()
        title = custom_title if custom_title else "Universal Data Report"

        # 3. Format report parts dynamically
        summary_text = prepare_summary_text(stats, custom_desc)
        num_table = create_numerical_table(stats['numerical_summary'])
        cat_table = create_categorical_table(stats['categorical_summary'])
        
        # 4. Generate PDF into an in-memory byte buffer
        pdf_buffer = io.BytesIO()
        
        generate_pdf(title, summary_text, num_table, cat_table, pdf_buffer)
        
        # Move buffer position to beginning before sending
        pdf_buffer.seek(0)
        
        # 5. Send the PDF buffer directly to the user as a download
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name="Automated_Sales_Report.pdf",
            mimetype="application/pdf"
        )
        
    except Exception as e:
        print("ERROR IN GENERATION PIPELINE:")
        traceback.print_exc()
        return f"An error occurred during report generation: {str(e)}", 500

# Vercel requires the app to be available for their serverless functions
if __name__ == "__main__":
    app.run(debug=True, port=5000)
