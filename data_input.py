import pandas as pd
import os

def load_data(file_obj, filename):
    """
    Loads data from a structured file stream (CSV or Excel).
    
    Args:
        file_obj: The file-like object stream (from Flask upload).
        filename (str): The name of the file to determine extension.
        
    Returns:
        pd.DataFrame: A pandas DataFrame containing the loaded data.
    """
    _, ext = os.path.splitext(filename)
    ext = ext.lower()
    
    try:
        # Move pointer to beginning of the stream just in case
        file_obj.seek(0)
        
        if ext == '.csv':
            df = pd.read_csv(file_obj)
        elif ext in ['.xls', '.xlsx']:
            df = pd.read_excel(file_obj)
        else:
            raise ValueError(f"Unsupported file format: {ext}. Only CSV and Excel are supported.")
            
        print(f"Successfully loaded {len(df)} rows from {filename}.")
        return df
    except Exception as e:
        print(f"Failed to load data: {str(e)}")
        raise
