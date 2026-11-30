"""07_carga_datos module."""


import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL

# ==========================================
# 1. EXTRACT - LEER CSV LIMPIO
# ==========================================

ruta_csv = (
    Path(__file__).resolve().parent.parent
    / "src" / "data" / "processed" / "datos_limpios.csv"
)

df = pd.read_csv(ruta_csv)

print("CSV limpio cargado correctamente")
print(f"Total de registros: {len(df)}")
print(f"Total de columnas: {len(df.columns)}")


# ==========================================
# 2. CONEXIÓN A POSTGRESQL
# ==========================================

conexion = URL.create(
    drivername="postgresql+psycopg2",
    username="**********",
    password="**********",
    host="**********",
    port=5432,
    database="**********"
)

engine = create_engine(conexion)


# ==========================================
# 3. LOAD - CARGAR DATOS
# ==========================================

try:
    df.to_sql(
        name="clientes_limpios",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000
    )

    print("\n========== CARGA DE DATOS ==========")
    print("Carga realizada correctamente")
    print("Base de datos: db_telefonica")
    print("Tabla: clientes_limpios")
    print(f"Registros cargados: {len(df)}")

    # ======================================
    # 4. VERIFICAR CARGA
    # ======================================

    resultado = pd.read_sql(
        "SELECT COUNT(*) AS total FROM clientes_limpios",
        engine
    )

    print("\n========== VERIFICACIÓN ==========")
    print(resultado.to_string(index=False))

except Exception as error:
    print(f"Error durante la carga: {error}")

finally:
    engine.dispose()
