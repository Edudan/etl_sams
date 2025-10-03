import sqlite3
from etl.config import BD_FILEPATH

def load_data(df):
    '''
    cargamos el df nuevo a la base de datos
    '''
    conn = sqlite3.connect(BD_FILEPATH)
    df.to_sql('calculo_Sams', conn, if_exists='replace', index=False)
    conn.close()
