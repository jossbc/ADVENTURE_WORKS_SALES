import pandas as pd
from config.conexion import get_connection

def etl_dim_cliente(query):

    try:
        # Conexión a OLTP y DW
        conn_oltp = get_connection("AdventureWorks2025")
        conn_dw = get_connection("DW_ADVENTUREWORKS2025")

        # Extraer
        df = pd.read_sql(query, conn_oltp)

        # Transformar
        # id
        df['id_cliente'] = df['CustomerID']

        # concatenar para usar el nombre completo
        df['nombre'] = df['FirstName'] + " " + df['LastName']

        # Tipo de cliente
        df['tipo_cliente'] = "persona"

        # Pasar el nombre de ciudad a minúsculas
        df['ciudad'] = df['City'].str.lower()

        df_final = df[['id_cliente', 'nombre', 'tipo_cliente', 'ciudad']]

        # Cargar
        cursor = conn_dw.cursor()
        insertados = 0

        for _, row in df_final.iterrows():

            cursor.execute("""
                SELECT COUNT(*) 
                FROM Dim_Cliente 
                WHERE id_cliente = ?
            """, row['id_cliente'])

            if cursor.fetchone()[0] == 0:

                cursor.execute("""
                    INSERT INTO Dim_Cliente
                    (id_cliente, nombre, tipo_cliente, ciudad)
                    VALUES (?, ?, ?, ?)
                """,
                row['id_cliente'],
                row['nombre'],
                row['tipo_cliente'],
                row['ciudad']
                )

                insertados += 1

        conn_dw.commit()

        print(f"ETL Dim_Cliente ejecutado correctamente. Registros insertados: {insertados}")

    except Exception as e:
        print("Error en ETL Dim_Cliente:", e)