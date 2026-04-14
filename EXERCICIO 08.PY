import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# ==============================
# 1. Ler dados
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Garantir colunas essenciais
# ==============================
colunas_necessarias = ['Valor_Total', 'Lucro']
for col in colunas_necessarias:
    if col not in df.columns:
        raise ValueError(f"Coluna '{col}' não encontrada no dataset")

# ==============================
# 3. Calcular margem com segurança
# ==============================
df['Margem_Lucro'] = np.where(
    df['Valor_Total'] > 0,
    (df['Lucro'] / df['Valor_Total']) * 100,
    0
).round(2)

print("\nDados com margem de lucro:")
print(df.head())

# ==============================
# 4. Função de análise genérica
# ==============================
def analisar_grupo(coluna):
    if coluna in df.columns:
        resultado = df.groupby(coluna).agg({
            'Valor_Total': 'sum',
            'Lucro': 'sum',
            'Margem_Lucro': 'mean'
        }).sort_values(by='Margem_Lucro', ascending=False)

        print(f"\nRentabilidade por {coluna}:")
        print(resultado.head(10))
        return resultado
    return None

# ==============================
# 5. Análises
# ==============================
margem_produto = analisar_grupo('Produto')
margem_categoria = analisar_grupo('Categoria_Produto')
margem_estado = analisar_grupo('Estado')
margem_cidade = analisar_grupo('Cidade')

# ==============================
# 6. Gráfico categoria
# ==============================
if margem_categoria is not None:
    plt.figure(figsize=(10, 5))
    sns.barplot(
        x=margem_categoria['Margem_Lucro'],
        y=margem_categoria.index
    )
    plt.title('Margem por Categoria')
    plt.xlabel('Margem (%)')
    plt.tight_layout()
    plt.show()

# ==============================
# 7. Top produtos
# ==============================
if margem_produto is not None:
    top_produtos = margem_produto.head(10).sort_values(by='Margem_Lucro')

    plt.figure(figsize=(10, 5))
    sns.barplot(
        x=top_produtos['Margem_Lucro'],
        y=top_produtos.index
    )
    plt.title('Top Produtos Mais Rentáveis')
    plt.xlabel('Margem (%)')
    plt.tight_layout()
    plt.show()