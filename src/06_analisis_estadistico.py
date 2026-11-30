
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. CARGAR DATASET REAL
# ==========================================

ruta_csv = (
    Path(__file__).resolve().parent.parent
    / "src" / "data" / "raw" / "Telco-Customer-Churn.csv"
)

df = pd.read_csv(ruta_csv)

# Convertir columnas numéricas
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

df["MonthlyCharges"] = pd.to_numeric(
    df["MonthlyCharges"], errors="coerce"
)

df["tenure"] = pd.to_numeric(
    df["tenure"], errors="coerce"
)

# ==========================================
# 2. MAP: CLASIFICAR ANTIGÜEDAD
# ==========================================

def clasificar_antiguedad(meses):
    if pd.isna(meses):
        return "Sin información"
    elif meses <= 12:
        return "0 a 12 meses"
    elif meses <= 24:
        return "13 a 24 meses"
    elif meses <= 48:
        return "25 a 48 meses"
    else:
        return "Más de 48 meses"

df["GrupoAntiguedad"] = df["tenure"].map(
    clasificar_antiguedad
)

# ==========================================
# 3. FILTER: CLIENTES CON CONTRATO MENSUAL
# ==========================================

clientes_mensuales = df[
    df["Contract"] == "Month-to-month"
    ].copy()

# ==========================================
# 4. COUNT: CONTAR ABANDONOS POR CONTRATO
# ==========================================

resumen_contratos = df.groupby("Contract").agg(
    TotalClientes=("customerID", "count"),
    ClientesChurn=("Churn", lambda x: (x == "Yes").sum())
).reset_index()

resumen_contratos["PorcentajeChurn"] = (
    resumen_contratos["ClientesChurn"]
    / resumen_contratos["TotalClientes"] * 100
)

# ==========================================
# 5. NUMPY: CALCULAR ESTADÍSTICAS
# ==========================================

promedio_mensual = np.mean(
    clientes_mensuales["MonthlyCharges"]
)

promedio_total = np.mean(
    clientes_mensuales["TotalCharges"].dropna()
)

porcentaje_mensual = (
    (clientes_mensuales["Churn"] == "Yes").sum()
    / len(clientes_mensuales) * 100
) if len(clientes_mensuales) else 0

# ==========================================
# 6. MOSTRAR TABLAS EN TERMINAL
# ==========================================

print("\n========== ABANDONO POR TIPO DE CONTRATO ==========")
print(resumen_contratos.round(2).to_string(index=False))

print("\n========== CLIENTES CON CONTRATO MENSUAL ==========")

columnas = [
    "customerID",
    "tenure",
    "MonthlyCharges",
    "TotalCharges",
    "Churn"
]

print(
    clientes_mensuales[columnas]
        .head(15)
        .to_string(index=False)
)

print("\n========== ESTADÍSTICAS ==========")

estadisticas = pd.DataFrame({
    "Indicador": [
        "Clientes con contrato mensual",
        "Cargo mensual promedio",
        "Cargo total promedio",
        "Porcentaje de abandono"
    ],
    "Resultado": [
        len(clientes_mensuales),
        round(promedio_mensual, 2),
        round(promedio_total, 2),
        round(porcentaje_mensual, 2)
    ]
})

print(estadisticas.to_string(index=False))

# ==========================================
# 7. MATPLOTLIB: GRÁFICO DE ABANDONO
# ==========================================

plt.figure(figsize=(9, 5))

plt.bar(
    resumen_contratos["Contract"],
    resumen_contratos["PorcentajeChurn"]
)

plt.title("Porcentaje de abandono por tipo de contrato")
plt.xlabel("Tipo de contrato")
plt.ylabel("Porcentaje de abandono (%)")

plt.tight_layout()
plt.savefig("churn_por_contrato.png", dpi=300)
plt.show()

print("\nAnálisis finalizado correctamente.")
