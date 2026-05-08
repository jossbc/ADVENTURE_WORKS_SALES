import pandas as pd
from config.conexion import get_connection

def etl_dim_categoria(query):

    try:
        # Conexión a OLTP y DW
        conn_oltp = get_connection("AdventureWorks2025")
        conn_dw = get_connection("DW_ADVENTUREWORKS2025")

        df = pd.read_sql(query, conn_oltp)

        # Transformar
        df['id_categoria'] = df['ProductCategoryID']

        # Pasar a mayúsculas
        df['nombre_categoria'] = df['nombre_categoria'].str.upper()

        df_final = df[['id_categoria', 'nombre_categoria']]

        # Cargar
        cursor = conn_dw.cursor()
        insertados = 0

        for _, row in df_final.iterrows():

            cursor.execute("""
                SELECT COUNT(*) FROM Dim_Categoria
                WHERE id_categoria = ?
            """, row['id_categoria'])

            if cursor.fetchone()[0] == 0:

                cursor.execute("""
                    INSERT INTO Dim_Categoria
                    (id_categoria, nombre_categoria)
                    VALUES (?, ?)
                """,
                row['id_categoria'],
                row['nombre_categoria']
                )

                insertados += 1

        conn_dw.commit()

        print(f"Dim_Categoria cargada. Insertados: {insertados}")

    except Exception as e:
        print("Error en Dim_Categoria:", e)