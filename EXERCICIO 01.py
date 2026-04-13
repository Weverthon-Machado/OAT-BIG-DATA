import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configurações para visualização
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
plt.style.use('seaborn-v0_8-whitegrid')

df = pd.read_csv('sales.csv')

# Exibindo as primeiras linhas do dataset
print("Primeiras 5 linhas do dataset:")
print(df.head()) 

print("Informações sobre o dataset:")
df.info()

print("\nEstatísticas descritivas:")
df.describe()


print(df.head()) 