import pandas as pd
from config.conexion import get_connection

def etl_hechos_ventas(query):

    try:
        # Conexión a OLTP y DW
        conn_oltp = get_connection("AdventureWorks2025")
        conn_dw = get_connection("DW_ADVENTUREWORKS2025")

        # Extraer
        df = pd.read_sql(query, conn_oltp)

        # Transformar

        # IDs
        df['id_producto'] = df['ProductID']
        df['id_cliente'] = df['CustomerID']
        df['id_territorio'] = df['TerritoryID']

        df['fecha'] = pd.to_datetime(df['OrderDate'])
        df['id_tiempo'] = df['fecha'].dt.strftime('%Y%m%d').astype(int)

        # Métricas
        df['cantidad'] = df['OrderQty']
        df['total_venta'] = df['LineTotal']
        df['descuento'] = df['UnitPriceDiscount']

        # Id único
        df['id_venta'] = (
            df['SalesOrderID'].astype(str) + "-" + df['ProductID'].astype(str)
        )

        df_final = df[['id_venta', 'id_producto', 'id_cliente', 'id_tiempo',
                       'id_territorio', 'cantidad', 'total_venta', 'descuento']]

        # Carga
        cursor = conn_dw.cursor()
        insertados = 0

        for _, row in df_final.iterrows():

            cursor.execute("""
                SELECT COUNT(*) 
                FROM Hechos_Ventas 
                WHERE id_venta = ?
            """, row['id_venta'])

            if cursor.fetchone()[0] == 0:

                cursor.execute("""
                    INSERT INTO Hechos_Ventas
                    (id_venta, id_producto, id_cliente, id_tiempo,
                     id_territorio, cantidad, total_venta, descuento)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                row['id_venta'],
                row['id_producto'],
                row['id_cliente'],
                row['id_tiempo'],
                row['id_territorio'],
                row['cantidad'],
                row['total_venta'],
                row['descuento']
                )

                insertados += 1

        conn_dw.commit()

        print(f"Hechos_Ventas cargada correctamente. Insertados: {insertados}")

    except Exception as e:
        print("Error en Hechos_Ventas:", e)