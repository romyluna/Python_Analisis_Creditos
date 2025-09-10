import pandas as pd

# Cargar dataset
df = pd.read_csv("creditos.csv")
#df = pd.read_csv(r"C:\Users\Romi\Desktop\python_Creditos\creditos\creditos.csv", encoding="utf-8")
print(df.head())

# Registros con monto negativo
negativos = df[df["monto_credito"] < 0]

# Fechas fuera de rango
df["fecha_otorgamiento"] = pd.to_datetime(df["fecha_otorgamiento"], errors="coerce")
fechas_invalidas = df[df["fecha_otorgamiento"].isna()]

# Saldos inconsistentes
inconsistentes = df[df["saldo"] > df["monto_credito"]]

print("Montos negativos:\n", negativos)
print("Fechas inválidas:\n", fechas_invalidas)
print("Saldos inconsistentes:\n", inconsistentes)