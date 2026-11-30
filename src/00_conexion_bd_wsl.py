"""01_conexion_bd_wsl module."""
import psycopg2

try:
    conexion = psycopg2.connect(
        host="**********",
        port="**********",
        database="**********",
        user="**********",
        password="**********"
    )

    print("¡Conexión exitosa con PostgreSQL!")

    conexion.close()

except Exception as error:
    print("Error de conexión:", error)
