import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# ==============================
# 1. Ler dados
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Ver métodos disponíveis
# ==============================
print("Métodos de envio disponíveis:")
print(df['Metodo_Envio'].unique())

# ==============================
# 3. Agrupamento
# ==============================
analise_envio = df.groupby('Metodo_Envio').agg({
    'Valor_Total': 'sum',
    'Quantidade': 'sum',
    'Lucro': 'sum'
})

# Número de transações (forma segura)
analise_envio['Num_Transacoes'] = df.groupby('Metodo_Envio').size()

# ==============================
# 4. Métricas adicionais
# ==============================
analise_envio['Valor_Medio_Transacao'] = (
    analise_envio['Valor_Total'] / analise_envio['Num_Transacoes']
)

analise_envio['Lucro_Medio_Transacao'] = (
    analise_envio['Lucro'] / analise_envio['Num_Transacoes']
)

# Margem com segurança
analise_envio['Margem_Lucro'] = np.where(
    analise_envio['Valor_Total'] > 0,
    (analise_envio['Lucro'] / analise_envio['Valor_Total']) * 100,
    0
).round(2)

print("\nAnálise por método de envio:")
print(analise_envio)

# ==============================
# 5. Gráfico
# ==============================
plt.figure(figsize=(10, 5))
sns.barplot(x=analise_envio.index, y=analise_envio['Valor_Total'])

plt.title('Vendas por Método de Envio')
plt.xlabel('Método')
plt.ylabel('Valor Total')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()