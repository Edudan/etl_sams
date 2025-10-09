import pandas as pd
from etl.extract import extract_data

# 1. Extract
df = extract_data()
print("Shape antes:", df.shape)
print("Duplicados detectados:", df.duplicated().sum())
print("\nNulos por columna antes de limpiar:")
print(df.isnull().sum())

 #ver duplicados
df = df.drop_duplicates()
print(f"Filas después de eliminar duplicados: {len(df)}")


