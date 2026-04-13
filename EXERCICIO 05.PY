import pandas as pd

# ==============================
# 1. Ler os dados
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Agrupar por vendedor
# ==============================
desempenho = df.groupby('Nome_Vendedor').agg({
    'Valor_Total': 'sum',     # total vendido
    'Nome_Vendedor': 'count'  # número de transações
}).rename(columns={'Nome_Vendedor': 'Transacoes'})

# ==============================
# 3. Ordenar pelos melhores
# ==============================
desempenho = desempenho.sort_values(by='Valor_Total', ascending=False)

# ==============================
# 4. Exibir resultado
# ==============================
print("Ranking de vendedores:")
print(desempenho)