from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
ENTRADA = BASE_DIR / "data" / "processed" / "datos_cargados.csv"
SALIDA = BASE_DIR / "data" / "processed" / "datos_limpios.csv"

def main():
    if not ENTRADA.exists():
        raise FileNotFoundError("Ejecuta primero 01_carga_datos.py.")

    df = pd.read_csv(ENTRADA)
    filas_iniciales = len(df)

    print("=== LIMPIEZA DE DATOS ===")
    print(f"Filas iniciales: {filas_iniciales}")

    df.columns = df.columns.str.strip().str.lower()
    for columna in df.select_dtypes(include=["object", "str"]).columns:
        df[columna] = df[columna].str.strip()

    duplicados = df.duplicated().sum()
    df = df.drop_duplicates()

    if "total_charges" in df.columns:
        df["total_charges"] = pd.to_numeric(df["total_charges"], errors="coerce")

    for columna in df.columns:
        if df[columna].isna().any():
            if pd.api.types.is_numeric_dtype(df[columna]):
                mediana = df[columna].median()
                df[columna] = df[columna].fillna(0 if pd.isna(mediana) else mediana)
            else:
                moda = df[columna].mode(dropna=True)
                reemplazo = moda.iloc[0] if not moda.empty else "Desconocido"
                df[columna] = df[columna].fillna(reemplazo)

    if "churn" in df.columns:
        df["churn_num"] = (
            df["churn"].astype(str).str.strip().str.lower()
                .map({"yes": 1, "no": 0, "sí": 1, "si": 1})
        )
        df["churn_num"] = df["churn_num"].fillna(0).astype(int)

    columnas_numericas = df.select_dtypes(include=np.number).columns
    df[columnas_numericas] = df[columnas_numericas].replace(
        [np.inf, -np.inf], np.nan
    )
    for columna in columnas_numericas:
        if df[columna].isna().any():
            mediana = df[columna].median()
            df[columna] = df[columna].fillna(0 if pd.isna(mediana) else mediana)

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(SALIDA, index=False, encoding="utf-8")

    print(f"Duplicados eliminados: {duplicados}")
    print(f"Filas finales: {len(df)}")
    print(f"Valores faltantes restantes: {int(df.isna().sum().sum())}")
    print(f"Archivo limpio guardado en: {SALIDA}")

if __name__ == "__main__":
    main()
