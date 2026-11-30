from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
ARCHIVO_CSV = BASE_DIR / "data" / "raw" / "Telco-Customer-Churn.csv"
CARPETA_PROCESADOS = BASE_DIR / "data" / "processed"

def main():
    CARPETA_PROCESADOS.mkdir(parents=True, exist_ok=True)

    if not ARCHIVO_CSV.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo:\n{ARCHIVO_CSV}\n"
            "Coloca Telco-Customer-Churn.csv dentro de data/raw."
        )

    df = pd.read_csv(ARCHIVO_CSV)

    print("=== CARGA DE DATOS ===")
    print(f"Filas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")
    print("\nPrimeros registros:")
    print(df.head())
    print("\nTipos de datos:")
    print(df.dtypes)

    salida = CARPETA_PROCESADOS / "datos_cargados.csv"
    df.to_csv(salida, index=False, encoding="utf-8")
    print(f"\nDatos guardados en: {salida}")

if __name__ == "__main__":
    main()
