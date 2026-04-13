import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 1. Ler o CSV
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')
# ==============================
# 2. Agrupar dados (forma melhor)
# ==============================
dados = df.groupby('Categoria_Produto').agg({
    'Quantidade': 'sum',
    'Valor_Total': 'sum'
}).sort_values(by='Valor_Total', ascending=False)

# ==============================
# 3. Exibir resultado
# ==============================
print("Vendas por categoria:")
print(dados)

# ==============================
# 4. Gráfico
# ==============================
plt.figure(figsize=(10, 5))
dados.plot(kind='bar')

plt.title('Vendas por Categoria de Produto')
plt.ylabel('Total')
plt.xlabel('Categoria')
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()