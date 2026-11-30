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
        raise FileNotFoundError("No existe datos_limpios.csv. Ejecuta los scripts 01 y 02.")

    REPORTES.mkdir(parents=True, exist_ok=True)
    GRAFICOS.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(ENTRADA)

    print("=== ANÁLISIS CON PANDAS DATAFRAME ===")
    print(f"Total de clientes: {len(df)}")

    if "churn" in df.columns:
        tasa = df["churn"].astype(str).str.lower().isin(["yes", "sí", "si"]).mean() * 100
        print(f"Tasa de Churn: {tasa:.2f}%")

    if {"contract", "churn"}.issubset(df.columns):
        tabla_contrato = pd.crosstab(
            df["contract"], df["churn"], normalize="index"
        ) * 100
        tabla_contrato.to_csv(REPORTES / "churn_por_contrato.csv")
        tabla_contrato.plot(kind="bar", figsize=(9, 5))
        plt.title("Porcentaje de Churn según tipo de contrato")
        plt.xlabel("Tipo de contrato")
        plt.ylabel("Porcentaje (%)")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig(GRAFICOS / "churn_por_contrato.png", dpi=150)
        plt.close()

    if {"internet_service", "churn"}.issubset(df.columns):
        pd.crosstab(df["internet_service"], df["churn"]).to_csv(
            REPORTES / "churn_por_internet.csv"
        )

    if "tenure" in df.columns and "churn" in df.columns:
        df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce")
        df["grupo_antiguedad"] = pd.cut(
            df["tenure"],
            bins=[-1, 12, 24, 48, np.inf],
            labels=["0-12 meses", "13-24 meses", "25-48 meses", "Más de 48 meses"]
        )
        pd.crosstab(
            df["grupo_antiguedad"], df["churn"], normalize="index"
        ).mul(100).to_csv(REPORTES / "churn_por_antiguedad.csv")

    if {"monthly_charges", "churn"}.issubset(df.columns):
        df["monthly_charges"] = pd.to_numeric(df["monthly_charges"], errors="coerce")
        df.groupby("churn")["monthly_charges"].mean().to_csv(
            REPORTES / "cargo_mensual_promedio_por_churn.csv"
        )

    print("\nAnálisis completado. Revisa la carpeta reports.")

if __name__ == "__main__":
    main()
