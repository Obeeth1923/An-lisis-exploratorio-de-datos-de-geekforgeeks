import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler, StandardScaler

sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)

np.random.seed(42)
n = 200

data = {
    "edad":        np.random.randint(18, 65, n),
    "salario":     np.random.normal(35000, 10000, n),
    "educacion":   np.random.choice(["Primaria", "Secundaria", "Universidad", "Posgrado"], n),
    "experiencia": np.random.randint(0, 40, n),
    "satisfaccion": np.random.choice(["Baja", "Media", "Alta"], n),
    "ventas":      np.random.normal(5000, 1500, n),
}

df = pd.DataFrame(data)
df.loc[np.random.choice(df.index, 15, replace=False), "salario"] = np.nan
df.loc[np.random.choice(df.index, 10, replace=False), "educacion"] = np.nan
df.loc[0, "salario"] = 200000
df.loc[1, "salario"] = -5000

print(df.shape)
print(df.dtypes)
print(df.isnull().sum())
print(df.head())

df["salario"].fillna(df["salario"].median(), inplace=True)
df["educacion"].fillna(df["educacion"].mode()[0], inplace=True)

print(df.describe())

fig, axes = plt.subplots(2, 3, figsize=(16, 10))
axes[0, 0].hist(df["edad"], bins=20, color="steelblue", edgecolor="black")
axes[0, 0].set_title("Distribución de Edad")
axes[0, 1].hist(df["salario"], bins=20, color="salmon", edgecolor="black")
axes[0, 1].set_title("Distribución de Salario")
axes[0, 2].boxplot(df["experiencia"], patch_artist=True, boxprops=dict(facecolor="lightgreen"))
axes[0, 2].set_title("Boxplot - Experiencia")
edu_counts = df["educacion"].value_counts()
axes[1, 0].bar(edu_counts.index, edu_counts.values, color="mediumpurple")
axes[1, 0].set_title("Educación")
sat_counts = df["satisfaccion"].value_counts()
axes[1, 1].bar(sat_counts.index, sat_counts.values, color="orange")
axes[1, 1].set_title("Satisfacción")
axes[1, 2].hist(df["ventas"], bins=20, color="teal", edgecolor="black")
axes[1, 2].set_title("Ventas")
plt.tight_layout()
plt.show()

numericas = df[["edad", "salario", "experiencia", "ventas"]]
print(numericas.corr())

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].scatter(df["experiencia"], df["salario"], alpha=0.5, color="steelblue")
axes[0].set_title("Experiencia vs Salario")
sns.heatmap(numericas.corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=axes[1])
axes[1].set_title("Mapa de Correlación")
plt.tight_layout()
plt.show()

sns.pairplot(numericas, diag_kind="hist", plot_kws={"alpha": 0.5})
plt.show()

def detectar_outliers_iqr(col):
    Q1, Q3 = col.quantile(0.25), col.quantile(0.75)
    IQR = Q3 - Q1
    return Q1 - 1.5 * IQR, Q3 + 1.5 * IQR

lim_inf, lim_sup = detectar_outliers_iqr(df["salario"])
df_limpio = df[(df["salario"] >= lim_inf) & (df["salario"] <= lim_sup)].copy()

df_limpio["salario_normalizado"]   = MinMaxScaler().fit_transform(df_limpio[["salario"]])
df_limpio["salario_estandarizado"] = StandardScaler().fit_transform(df_limpio[["salario"]])
df_limpio["log_salario"]           = np.log1p(df_limpio["salario"])

print(df_limpio[["salario", "salario_normalizado", "salario_estandarizado", "log_salario"]].head())
