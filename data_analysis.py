import pandas as pd
import numpy as np

def compute_statistics(df):
    """
    Intelligently analyzes any DataFrame and calculates key statistics
    based on the data types of the columns.
    
    Args:
        df (pd.DataFrame): The input dataframe of any structure.
        
    Returns:
        dict: A dictionary containing dynamic calculated statistics.
    """
    if df.empty:
        raise ValueError("The provided dataset is empty.")

    stats = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'numerical_summary': [],
        'categorical_summary': []
    }
    
    # 1. Analyze Numerical Columns
    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
         stats['numerical_summary'].append({
             'Column': col,
             'Sum': df[col].sum(),
             'Average': df[col].mean(),
             'Min': df[col].min(),
             'Max': df[col].max()
         })
         
    # 2. Analyze Categorical/Text Columns
    cat_cols = df.select_dtypes(exclude=[np.number]).columns
    for col in cat_cols:
        # Get most frequent value if available
        mode_val = df[col].mode()
        most_frequent = mode_val.iloc[0] if not mode_val.empty else "N/A"
        
        stats['categorical_summary'].append({
            'Column': col,
            'Unique_Values': df[col].nunique(),
            'Most_Frequent': most_frequent,
            'Missing_Values': df[col].isnull().sum()
        })
        
    return stats
