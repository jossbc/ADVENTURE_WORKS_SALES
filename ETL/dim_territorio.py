import pandas as pd
from config.conexion import get_connection

def etl_dim_territorio(query):

    try:
        # Conexión a OLTP y DW
        conn_oltp = get_connection("AdventureWorks2025")
        conn_dw = get_connection("DW_ADVENTUREWORKS2025")

        # Extraer
        df = pd.read_sql(query, conn_oltp)

        # Transformar
        # Mapear campos
        df['id_territorio'] = df['TerritoryID']

        # Convertir campos a minúsculas
        df['pais'] = df['pais'].str.lower()
        df['region'] = df['region'].str.lower()

        df_final = df[['id_territorio', 'pais', 'region']]

        # Cargar
        cursor = conn_dw.cursor()
        insertados = 0

        for _, row in df_final.iterrows():

            cursor.execute("""
                SELECT COUNT(*) 
                FROM Dim_Territorio 
                WHERE id_territorio = ?
            """, row['id_territorio'])

            if cursor.fetchone()[0] == 0:

                cursor.execute("""
                    INSERT INTO Dim_Territorio
                    (id_territorio, pais, region)
                    VALUES (?, ?, ?)
                """,
                row['id_territorio'],
                row['pais'],
                row['region']
                )

                insertados += 1

        conn_dw.commit()

        print(f"ETL Dim_Territorio ejecutado correctamente. Registros insertados: {insertados}")

    except Exception as e:
        print("Error en ETL Dim_Territorio:", e)