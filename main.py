import sys
from ETL.dim_tiempo import etl_dim_tiempo
from ETL.dim_territorio import etl_dim_territorio
from ETL.dim_cliente import etl_dim_cliente
from ETL.dim_categoria import etl_dim_categoria
from ETL.dim_Subcategoria import etl_dim_subcategoria
from ETL.dim_producto import etl_dim_producto
from ETL.hechos_ventas import etl_hechos_ventas

if __name__ == "__main__":

    if len(sys.argv) < 3:
        print("El uso para probar los ETLs es el siguiente:")
        print("python main.py <tipo_etl> <query>")
        print("Tipos de ETL: tiempo, territorio, cliente, categoria, subcategoria, producto y hechos.")
        sys.exit()

    tipo = sys.argv[1]
    query = sys.argv[2]

    if tipo == "tiempo":
        etl_dim_tiempo(query)
    elif tipo == "territorio":
        etl_dim_territorio(query)
    elif tipo == "cliente":
        etl_dim_cliente(query)
    elif tipo == "categoria":
        etl_dim_categoria(query)
    elif tipo == "subcategoria":
        etl_dim_subcategoria(query)
    elif tipo == "producto":
        etl_dim_producto(query)
    elif tipo == "hechos":
        etl_hechos_ventas(query)
    else:
        print("Tipo de ETL no válido")
        