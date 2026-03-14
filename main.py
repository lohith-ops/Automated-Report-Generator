import os
import sys

# Import custom modules
from data_input import load_data
from data_analysis import compute_statistics
from report_formatting import prepare_summary_text, create_numerical_table, create_categorical_table
from pdf_generation import generate_pdf

def main():
    """
    Orchestrates the Automated Report Generation System pipeline.
    """
    # Configuration
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "sales_data.csv")
    output_pdf = os.path.join(script_dir, "automated_sales_report.pdf")
    
    print("--- Starting Automated Report Generation Pipeline ---")
    
    try:
        # Step 1: Data Input
        with open(input_file, 'rb') as f:
            df = load_data(f, os.path.basename(input_file))
        
        # Step 2: Data Analysis
        stats = compute_statistics(df)
        print("Data analysis completed successfully.")
        
        # Step 3: Report Formatting
        summary_text = prepare_summary_text(stats)
        num_table = create_numerical_table(stats['numerical_summary'])
        cat_table = create_categorical_table(stats['categorical_summary'])
        print("Report layout formatting constructed.")
        
        # Step 4: PDF Generation
        report_title = "Automated System generated Sales & Performance Report"
        generate_pdf(report_title, summary_text, num_table, cat_table, output_pdf)
        
        print("\nPipeline finished successfully!")
        print(f"Output saved at: {output_pdf}")
        
    except Exception as e:
        print(f"\n[CRITICAL ERROR] Pipeline failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
