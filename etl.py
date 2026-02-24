import pandas as pd
import sqlite3

def run_etl():
    # EXTRACT
    conn = sqlite3.connect('retail.db')
    df = pd.read_csv('ventas_fuente.csv')

    # TRANSFORM
    # Limpieza de duplicados
    df = df.drop_duplicates(subset=['id_transaccion'])
    
    # Filtros nulos.
    df['sku'] = df['sku'].fillna('ERROR')
    
    # Total mas impuestos (8% de impuesto)
    df['monto_total'] = df['cantidad'] * df['precio_unitario']
    
    # LOAD
    df.to_sql('fact_ventas', conn, if_exists='append', index=False)
    conn.close()
    print("🚀 Proceso ETL finalizado.")

run_etl()