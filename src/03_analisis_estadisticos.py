from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
ENTRADA = BASE_DIR / "data" / "processed" / "datos_limpios.csv"
REPORTES = BASE_DIR / "reports"
GRAFICOS = REPORTES / "figures"

def main():
    if not ENTRADA.exists():
        raise FileNotFoundError("Ejecuta primero 01_carga_datos.py y 02_limpieza_datos.py.")

    REPORTES.mkdir(parents=True, exist_ok=True)
    GRAFICOS.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(ENTRADA)

    print("=== ANÁLISIS ESTADÍSTICO CON NUMPY ===")

    for columna in ["tenure", "monthly_charges", "total_charges"]:
        if columna in df.columns:
            valores = pd.to_numeric(df[columna], errors="coerce").dropna().to_numpy()
            if valores.size:
                print(f"\n{columna}:")
                print(f"  Media: {np.mean(valores):.2f}")
                print(f"  Mediana: {np.median(valores):.2f}")
                print(f"  Desviación estándar: {np.std(valores):.2f}")
                print(f"  Mínimo: {np.min(valores):.2f}")
                print(f"  Máximo: {np.max(valores):.2f}")

    if "churn" in df.columns:
        conteo = df["churn"].value_counts()
        plt.figure(figsize=(7, 5))
        conteo.plot(kind="bar")
        plt.title("Cantidad de clientes por estado de Churn")
        plt.xlabel("Churn")
        plt.ylabel("Número de clientes")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig(GRAFICOS / "clientes_por_churn.png", dpi=150)
        plt.close()

    if "tenure" in df.columns:
        tenure = pd.to_numeric(df["tenure"], errors="coerce").dropna().to_numpy()
        if tenure.size:
            plt.figure(figsize=(8, 5))
            plt.hist(tenure, bins=20, edgecolor="black")
            plt.title("Distribución de antigüedad de los clientes")
            plt.xlabel("Antigüedad (meses)")
            plt.ylabel("Número de clientes")
            plt.tight_layout()
            plt.savefig(GRAFICOS / "distribucion_antiguedad.png", dpi=150)
            plt.close()

    df.describe(include="all").transpose().to_csv(
        REPORTES / "resumen_estadistico.csv", encoding="utf-8"
    )
    print("\nGráficos y resumen guardados en la carpeta reports.")

if __name__ == "__main__":
    main()
