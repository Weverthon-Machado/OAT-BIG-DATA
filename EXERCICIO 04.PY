import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 1. Ler o CSV
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')
# ==============================
# 2. Converter data
# ==============================
df['Data'] = pd.to_datetime(df['Data'])

# Criar coluna de mês (formato datetime melhor)
df['Mes'] = df['Data'].dt.to_period('M')

# ==============================
# 3. Agrupar vendas por mês
# ==============================
vendas_mensais = df.groupby('Mes')['Valor_Total'].sum().reset_index()

# Converter para string só para exibir no gráfico
vendas_mensais['Mes'] = vendas_mensais['Mes'].astype(str)

print("Vendas mensais:")
print(vendas_mensais)

# ==============================
# 4. Gráfico de linha
# ==============================
plt.figure(figsize=(12, 6))
plt.plot(vendas_mensais['Mes'], vendas_mensais['Valor_Total'], marker='o')

plt.title('Tendência de Vendas ao Longo do Tempo')
plt.xlabel('Mês')
plt.ylabel('Valor Total de Vendas (R$)')
plt.xticks(rotation=45)
plt.grid(True)

# ==============================
# 5. Valores no gráfico
# ==============================
for i, valor in enumerate(vendas_mensais['Valor_Total']):
    plt.annotate(f'R${valor:,.0f}',
                 (vendas_mensais['Mes'][i], valor),
                 textcoords="offset points",
                 xytext=(0,10),
                 ha='center')

plt.tight_layout()
plt.show()