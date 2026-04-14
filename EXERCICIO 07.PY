import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

# ==============================
# 1. Ler os dados
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Selecionar variáveis numéricas
# ==============================
variaveis_numericas = df.select_dtypes(include=['int64', 'float64'])

# ==============================
# 3. Matriz de correlação
# ==============================
matriz_correlacao = variaveis_numericas.corr()

print("Matriz de Correlação:")
print(matriz_correlacao)

# ==============================
# 4. Heatmap
# ==============================
plt.figure(figsize=(12, 10))
sns.heatmap(matriz_correlacao, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Matriz de Correlação')
plt.show()

# ==============================
# 5. Correlações com Valor_Total
# ==============================
if 'Valor_Total' in matriz_correlacao.columns:
    print("\nCorrelações com Valor_Total:")
    print(matriz_correlacao['Valor_Total'].sort_values(ascending=False))

# ==============================
# 6. Gráficos de dispersão (somente se colunas existirem)
# ==============================
plt.figure(figsize=(12, 8))

if 'Preco_Unitario' in df.columns:
    plt.subplot(2, 2, 1)
    sns.scatterplot(x='Preco_Unitario', y='Valor_Total', data=df)
    plt.title('Preço x Valor')

if 'Quantidade' in df.columns:
    plt.subplot(2, 2, 2)
    sns.scatterplot(x='Quantidade', y='Valor_Total', data=df)
    plt.title('Quantidade x Valor')

if 'Desconto' in df.columns:
    plt.subplot(2, 2, 3)
    sns.scatterplot(x='Desconto', y='Valor_Total', data=df)
    plt.title('Desconto x Valor')

if 'Custo' in df.columns and 'Lucro' in df.columns:
    plt.subplot(2, 2, 4)
    sns.scatterplot(x='Custo', y='Lucro', data=df)
    plt.title('Custo x Lucro')

plt.tight_layout()
plt.show()

# ==============================
# 7. Correlação com Pearson (seguro)
# ==============================
print("\nCorrelação de Pearson:")

def calcular_corr(col1, col2):
    if col1 in df.columns and col2 in df.columns:
        dados_limpos = df[[col1, col2]].dropna()
        if len(dados_limpos) > 1:
            corr, p = pearsonr(dados_limpos[col1], dados_limpos[col2])
            print(f"{col1} x {col2}: {corr:.3f} (p={p:.3f})")

calcular_corr('Preco_Unitario', 'Valor_Total')
calcular_corr('Quantidade', 'Valor_Total')
calcular_corr('Desconto', 'Valor_Total')
calcular_corr('Custo', 'Lucro')