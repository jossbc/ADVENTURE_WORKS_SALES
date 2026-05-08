import pyodbc

def get_connection(database):
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost;"
            f"DATABASE={database};"
            "Trusted_Connection=yes;"
        )
        return conn
    except Exception as e:
        print("Error de conexión:", e)