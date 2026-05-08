import pandas as pd
from config.conexion import get_connection

def etl_dim_subcategoria(query):

    try:
        # Conexión a OLTP y DW
        conn_oltp = get_connection("AdventureWorks2025")
        conn_dw = get_connection("DW_ADVENTUREWORKS2025")

        df = pd.read_sql(query, conn_oltp)

        # Transformar
        df['id_subcategoria'] = df['ProductSubcategoryID']
        df['nombre_subcategoria'] = df['nombre_subcategoria'].str.lower()
        df['id_categoria'] = df['ProductCategoryID']

        df_final = df[['id_subcategoria', 'nombre_subcategoria', 'id_categoria']]

        # Cargar
        cursor = conn_dw.cursor()
        insertados = 0

        for _, row in df_final.iterrows():

            cursor.execute("""
                SELECT COUNT(*) FROM Dim_Subcategoria
                WHERE id_subcategoria = ?
            """, row['id_subcategoria'])

            if cursor.fetchone()[0] == 0:

                cursor.execute("""
                    INSERT INTO Dim_Subcategoria
                    (id_subcategoria, nombre_subcategoria, id_categoria)
                    VALUES (?, ?, ?)
                """,
                row['id_subcategoria'],
                row['nombre_subcategoria'],
                row['id_categoria']
                )

                insertados += 1

        conn_dw.commit()

        print(f"Dim_Subcategoria cargada. Insertados: {insertados}")

    except Exception as e:
        print("Error en Dim_Subcategoria:", e)