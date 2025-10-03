import os
import pandas as pd
from etl.config import CSV_FILEPATH

def extract_data():
    """Extrae los datos del archivo CSV y los carga en un DataFrame de pandas."""
    if not os.path.exists(CSV_FILEPATH):
        raise FileNotFoundError(f"El archivo {CSV_FILEPATH} no existe.")
    
    df = pd.read_csv(CSV_FILEPATH)
    return df