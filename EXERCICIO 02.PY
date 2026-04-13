import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 1. Ler o arquivo CSV
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Ver colunas
# ==============================
print("Colunas disponíveis no DataFrame:")
print(df.columns)

# ==============================
# 3. Agrupar dados
# ==============================
vendas_por_cidade = df.groupby('Cidade')['Valor_Total'].sum().sort_values(ascending=False)

print("\nTotal de vendas por cidade:")
print(vendas_por_cidade)

# ==============================
# 4. Criar gráfico
# ==============================
plt.figure(figsize=(10, 6))
vendas_por_cidade.plot(kind='bar')

plt.title('Total de Vendas por Cidade')
plt.xlabel('Cidade')
plt.ylabel('Total de Vendas (R$)')
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)

# ==============================
# 5. Mostrar valores nas barras
# ==============================
for i, valor in enumerate(vendas_por_cidade):
    plt.text(i, valor, f'R${valor:,.0f}', ha='center')

plt.tight_layout()
plt.show()