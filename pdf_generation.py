from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
import datetime

def generate_pdf(report_title, summary_text, num_table, cat_table, output_dest):
    """
    Renders the final PDF report with a consistent structured layout.
    output_dest can be a string filepath OR a file-like object (like BytesIO).
    """
    if isinstance(output_dest, str):
        print(f"Generating PDF report to: {output_dest}...")
    else:
        print("Generating PDF report to in-memory buffer...")
        
    # 1. Setup the PDF document with professional margins
    doc = SimpleDocTemplate(
        output_dest, 
        pagesize=letter, 
        rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40
    )
    elements = []
    
    # 2. Extract standard styles and define custom typography
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'MainTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        textColor=colors.HexColor("#2C3E50"),
        alignment=TA_CENTER,
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'SubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=11,
        textColor=colors.HexColor("#7F8C8D"),
        alignment=TA_CENTER,
        spaceAfter=25
    )
    
    section_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        textColor=colors.HexColor("#1A5276"),
        spaceBefore=20,
        spaceAfter=15
    )
    
    normal_style = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        textColor=colors.HexColor("#34495E"),
        leading=16
    )
    
    brand_style = ParagraphStyle(
        'Brand',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        textColor=colors.HexColor("#95A5A6"),
        alignment=TA_CENTER
    )
    
    # --- BUILDING THE DOCUMENT ---
    
    # Title
    elements.append(Paragraph(report_title.upper(), title_style))
    
    # Generation Date / Subtitle
    date_str = datetime.datetime.now().strftime("%B %d, %Y - %I:%M %p")
    elements.append(Paragraph(f"Secure Automated Data Analysis Report  |  Generated on {date_str}", subtitle_style))
    
    # Clean Divider Line
    line_table = Table([['']], colWidths=[530], style=[
        ('LINEBELOW', (0,0), (-1,-1), 1, colors.HexColor("#BDC3C7")),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0)
    ])
    elements.append(line_table)
    elements.append(Spacer(1, 20))
    
    # User's Custom Dataset Description
    if summary_text.strip():
        elements.append(Paragraph("Dataset Overview", section_style))
        elements.append(Paragraph(summary_text, normal_style))
        elements.append(Spacer(1, 20))
    
    # Dynamic Numerical Table
    if num_table:
        elements.append(Paragraph("Numerical Data Summary", section_style))
        elements.append(num_table)
        elements.append(Spacer(1, 20))
        
    # Dynamic Categorical Table
    if cat_table:
        elements.append(Paragraph("Categorical / Text Data Summary", section_style))
        elements.append(cat_table)
        elements.append(Spacer(1, 20))
    
    # Build the physical document
    try:
        doc.build(elements)
        if isinstance(output_dest, str):
            print("PDF report generation complete!")
    except Exception as e:
         print(f"Failed to generate PDF: {e}")
         raise
