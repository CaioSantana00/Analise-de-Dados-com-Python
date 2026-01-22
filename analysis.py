import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregamento dos dados
df = pd.read_csv("cancelamentos.csv")

# Limpeza básica
df.dropna(inplace=True)

# Análise exploratória
print(df.describe())

# Visualização simples
sns.countplot(data=df, x="cancelado")
plt.show()
