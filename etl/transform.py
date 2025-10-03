import pandas as pd

def clean_data(df):

    #Reemplazar los null a 0 en columan 4 'precios'
    df = df.fillna({'precio':0, 'cantidad':0})


    return df