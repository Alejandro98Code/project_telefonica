from pathlib import Path
import os
from getpass import getpass

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError

BASE_DIR = Path(__file__).resolve().parent
ENTRADA = BASE_DIR / "data" / "processed" / "datos_limpios.csv"

# Estos valores coinciden con la configuración indicada para PostgreSQL en WSL.
# Puedes sobrescribirlos mediante variables de entorno.
DB_HOST = os.getenv("DB_HOST", "**********")
DB_PORT = os.getenv("DB_PORT", "**********")
DB_NAME = os.getenv("DB_NAME", "**********")
DB_USER = os.getenv("DB_USER", "**********")
DB_PASSWORD = os.getenv("DB_PASSWORD") or getpass("Contraseña de PostgreSQL: ")

# Se carga el CSV limpio a una tabla de staging, sin modificar las 10 tablas
# del modelo relacional que ya hayas creado.
TABLA_DESTINO = "staging_telco"

def main():
    if not ENTRADA.exists():
        raise FileNotFoundError(
            "No existe datos_limpios.csv. Ejecuta primero los archivos 01 y 02."
        )

    df = pd.read_csv(ENTRADA)

    if df.empty:
        print("El archivo no contiene registros.")
        return

    url = URL.create(
        drivername="postgresql+psycopg",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
    )

    engine = create_engine(url)

    try:
        # Verifica que la conexión y la base de datos estén disponibles.
        with engine.connect() as conexion:
            conexion.execute(text("SELECT 1"))

        print("Conexión exitosa con PostgreSQL.")
        print(f"Base de datos: {DB_NAME}")
        print(f"Host: {DB_HOST}:{DB_PORT}")

        # Reemplaza únicamente staging_telco en cada ejecución.
        # No elimina ni altera las demás tablas de la base de datos.
        df.to_sql(
            name=TABLA_DESTINO,
            con=engine,
            if_exists="replace",
            index=False,
            chunksize=1000,
            method="multi",
        )

        print(f"Registros cargados: {len(df)}")
        print(f"Tabla creada/actualizada: public.{TABLA_DESTINO}")

        with engine.connect() as conexion:
            total = conexion.execute(
                text(f'SELECT COUNT(*) FROM "{TABLA_DESTINO}"')
            ).scalar_one()
        print(f"Registros verificados en PostgreSQL: {total}")

    except SQLAlchemyError as error:
        print(f"Error al conectar o cargar datos en PostgreSQL:\n{error}")
        raise
    finally:
        engine.dispose()

if __name__ == "__main__":
    main()
