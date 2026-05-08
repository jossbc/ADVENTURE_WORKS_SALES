import pandas as pd
from config.conexion import get_connection

def etl_dim_tiempo(query):

    try:
        # Conexión a OLTP y DW
        conn_oltp = get_connection("AdventureWorks2025")
        conn_dw = get_connection("DW_ADVENTUREWORKS2025")

        # Extraer
        df = pd.read_sql(query, conn_oltp)

        # Transformar
        df['fecha'] = pd.to_datetime(df['OrderDate'])
        df['anio'] = df['fecha'].dt.year
        df['mes'] = df['fecha'].dt.month
        df['nombre_mes'] = df['fecha'].dt.month_name()
        df['trimestre'] = df['fecha'].dt.quarter

        df['id_tiempo'] = df['fecha'].dt.strftime('%Y%m%d').astype(int)

        df_final = df[['id_tiempo', 'fecha', 'anio', 'mes', 'nombre_mes', 'trimestre']]

        # Cargar
        cursor = conn_dw.cursor()
        insertados = 0

        for _, row in df_final.iterrows():

            cursor.execute("""
                SELECT COUNT(*) 
                FROM Dim_Tiempo 
                WHERE id_tiempo = ?
            """, row['id_tiempo'])

            if cursor.fetchone()[0] == 0:

                cursor.execute("""
                    INSERT INTO Dim_Tiempo
                    (id_tiempo, fecha, anio, mes, nombre_mes, trimestre)
                    VALUES (?, ?, ?, ?, ?, ?)
                """,
                row['id_tiempo'],
                row['fecha'],
                row['anio'],
                row['mes'],
                row['nombre_mes'],
                row['trimestre']
                )

                insertados += 1

        conn_dw.commit()

        print(f"ETL Dim_Tiempo ejecutado correctamente. Registros insertados: {insertados}")

    except Exception as e:
        print("Error en ETL Dim_Tiempo:", e)