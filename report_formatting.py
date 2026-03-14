from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle

def format_number(value):
    """Formats an integer or float with thousand separators."""
    if isinstance(value, float):
         return f"{value:,.2f}"
    return f"{value:,}"

def prepare_summary_text(stats, custom_description=""):
    """
    Generates a structured executive summary text block based on dynamic stats.
    """
    if custom_description:
        return custom_description
        
    return "This document contains a high-level automated statistical analysis of the dataset distributions and distinct categoricals."

def create_numerical_table(num_stats):
    """
    Creates a dynamic table summarizing the numerical columns.
    """
    if not num_stats:
        return None
        
    table_data = [["Numerical Column", "Sum", "Average", "Min", "Max"]]
    for row in num_stats:
        table_data.append([
            row['Column'],
            format_number(row['Sum']),
            format_number(row['Average']),
            format_number(row['Min']),
            format_number(row['Max'])
        ])
        
    return _build_styled_table(table_data, colWidths=[150, 80, 80, 80, 80])

def create_categorical_table(cat_stats):
    """
    Creates a dynamic table summarizing the categorical columns.
    """
    if not cat_stats:
        return None
        
    table_data = [["Categorical Column", "Unique Values", "Most Frequent", "Missing Values"]]
    for row in cat_stats:
        table_data.append([
            row['Column'],
            format_number(row['Unique_Values']),
            str(row['Most_Frequent'])[:30], # Truncate if too long
            format_number(row['Missing_Values'])
        ])
        
    return _build_styled_table(table_data, colWidths=[150, 100, 150, 100])

def _build_styled_table(table_data, colWidths):
    """Helper method to apply standard styling to ReportLab tables."""
    tbl = Table(table_data, colWidths=colWidths)
    
    style = TableStyle([
        # Header Style
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1A5276")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        
        # Body Style
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor("#F2F4F4")),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
        ('TOPPADDING', (0, 1), (-1, -1), 6),
        
        # Grid
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor("#BDC3C7")),
        
        # Alternating row colors
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor("#E5E8E8"), colors.HexColor("#F2F4F4")])
    ])
    tbl.setStyle(style)
    return tbl
