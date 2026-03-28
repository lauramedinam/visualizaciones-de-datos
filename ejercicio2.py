import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.read_csv("heart.csv")

# Limpieza
df = df.drop(columns=["Unnamed: 0"])
df = df.dropna(subset=["Ca", "Thal"])
df = df[(df["Age"] > 0) & (df["Age"] < 100)]

# Análisis
edad_prom = df.groupby("AHD")["Age"].mean()
print(edad_prom)

# 📊 Gráfica 1 - Histograma
plt.figure()
plt.hist(df["Chol"])
plt.title("Distribución colesterol")
plt.show()

# 📊 Gráfica 2 - Dispersión
plt.figure()
plt.scatter(df["Age"], df["RestBP"])
plt.title("Edad vs Presión")
plt.show()

# 📊 Gráfica 3 - Boxplot
plt.figure()
sns.boxplot(x="AHD", y="Age", data=df)
plt.title("Edad vs Enfermedad")
plt.show()

# 📊 Plotly
fig = px.scatter(df, x="Age", y="RestBP", color="AHD")
fig.show()