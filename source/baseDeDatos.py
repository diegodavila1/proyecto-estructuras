import psycopg2
from psycopg2 import OperationalError

def createConnection(db_name, db_user, db_password, db_host, db_port):
    connection = None
    try:
        connection = psycopg2.connect(
            database=db_name,
            user=db_user,
            password=db_password,
            host=db_host,
            port=db_port,
        )
        print("Connection to PostgreSQL DB successful")
    except OperationalError as e:
        print(f"Error de conexión: {e}")
    return connection

def select(connection, query):
    if connection is None:
        return None
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        connection.close()
        return result
    except OperationalError as e:
        print(f"Error en consulta: {e}")
        return None

def getBiblioteca():
    base = "baseCanciones"
    usuario = "lector"
    contrasenia = "leer"
    ip = "127.0.0.1"
    port = "5432"
    tabla = "cancion"

    connection = createConnection(base, usuario, contrasenia, ip, port)
    query = f'''SELECT * FROM {tabla}'''
    return select(connection, query)

if __name__ == "__main__":
    print(getBiblioteca())