import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

# ==============================
# 1. Ler dados
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Garantir coluna de desconto
# ==============================
if 'Desconto' not in df.columns:
    raise ValueError("Coluna 'Desconto' não encontrada")

# ==============================
# 3. Converter para percentual
# ==============================
df['Desconto_Percentual'] = df['Desconto'] * 100

print("Estatísticas dos descontos:")
print(df['Desconto_Percentual'].describe())

# ==============================
# 4. Criar faixas de desconto
# ==============================
faixas_desconto = [0, 5, 10, 15, 20, 100]
labels_faixas = ['0-5%', '5-10%', '10-15%', '15-20%', '20%+']

df['Faixa_Desconto'] = pd.cut(
    df['Desconto_Percentual'],
    bins=faixas_desconto,
    labels=labels_faixas,
    right=False
)

# ==============================
# 5. Análise por faixa
# ==============================
analise_desconto = df.groupby('Faixa_Desconto').agg({
    'Valor_Total': 'sum',
    'Quantidade': 'sum'
})

# Número de transações (forma segura)
analise_desconto['Num_Transacoes'] = df.groupby('Faixa_Desconto').size()

# Métricas médias
analise_desconto['Valor_Medio_Transacao'] = analise_desconto['Valor_Total'] / analise_desconto['Num_Transacoes']
analise_desconto['Quantidade_Media'] = analise_desconto['Quantidade'] / analise_desconto['Num_Transacoes']

print("\nAnálise por faixa de desconto:")
print(analise_desconto)

# ==============================
# 6. Gráfico
# ==============================
plt.figure(figsize=(10, 5))
sns.barplot(x=analise_desconto.index, y=analise_desconto['Valor_Total'])
plt.title('Vendas por Faixa de Desconto')
plt.xlabel('Faixa de Desconto')
plt.ylabel('Valor Total')
plt.show()

# ==============================
# 7. Correlação (RESPOSTA DA QUESTÃO)
# ==============================
dados_validos = df[['Desconto_Percentual', 'Quantidade']].dropna()

corr, p = pearsonr(
    dados_validos['Desconto_Percentual'],
    dados_validos['Quantidade']
)

print(f"\nCorrelação entre desconto e quantidade vendida: {corr:.3f} (p={p:.3f})")