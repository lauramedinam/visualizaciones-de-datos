import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.read_csv("ventas.csv")

# Limpieza
df = df.dropna(subset=["CustomerID"])
df = df[df["Cantidad"] > 0]

# Transformación
df["Total_Venta"] = df["Cantidad"] * df["Precio"]
df["Fecha"] = pd.to_datetime(df["Fecha"])
df["Mes"] = df["Fecha"].dt.month

# Análisis
ventas_pais = df.groupby("Pais")["Total_Venta"].sum().reset_index()
ventas_mes = df.groupby("Mes")["Total_Venta"].sum().reset_index()

# 📊 Gráfica 1 - Barras
plt.figure()
plt.bar(ventas_pais["Pais"], ventas_pais["Total_Venta"])
plt.title("Ventas por País")
plt.xticks(rotation=45)
plt.show()

# 📊 Gráfica 2 - Línea
plt.figure()
plt.plot(ventas_mes["Mes"], ventas_mes["Total_Venta"], marker='o')
plt.title("Ventas por Mes")
plt.show()

# 📊 Gráfica 3 - Boxplot
plt.figure()
sns.boxplot(x=df["Total_Venta"])
plt.title("Distribución de ventas")
plt.show()

# 📊 Plotly
fig = px.bar(ventas_pais, x="Pais", y="Total_Venta")
fig.show()