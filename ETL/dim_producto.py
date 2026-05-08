import pandas as pd
from config.conexion import get_connection

def etl_dim_producto(query):

    try:
        # Conexión a OLTP y DW
        conn_oltp = get_connection("AdventureWorks2025")
        conn_dw = get_connection("DW_ADVENTUREWORKS2025")

        df = pd.read_sql(query, conn_oltp)

        #Tranformar
        df['id_producto'] = df['ProductID']

        # Concatenación
        df['nombre_producto'] = df['nombre_producto'] + " producto"

        df['id_subcategoria'] = df['ProductSubcategoryID']

        df_final = df[['id_producto', 'nombre_producto', 'id_subcategoria']]

        #Cargar
        cursor = conn_dw.cursor()
        insertados = 0

        for _, row in df_final.iterrows():

            cursor.execute("""
                SELECT COUNT(*) FROM Dim_Producto
                WHERE id_producto = ?
            """, row['id_producto'])

            if cursor.fetchone()[0] == 0:

                cursor.execute("""
                    INSERT INTO Dim_Producto
                    (id_producto, nombre_producto, id_subcategoria)
                    VALUES (?, ?, ?)
                """,
                row['id_producto'],
                row['nombre_producto'],
                row['id_subcategoria']
                )

                insertados += 1

        conn_dw.commit()

        print(f"Dim_Producto cargada. Insertados: {insertados}")

    except Exception as e:
        print("Error en Dim_Producto:", e)