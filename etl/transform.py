import pandas as pd

def clean_data(df):

    #Reemplazar los null a 0 en columan 4 'precios'
    df = df.fillna({'precio':0, 'cantidad':0})

    #ver duplicados
    df = df.drop_duplicates()
    print(f"Filas después de eliminar duplicados: {len(df)}")


    return df