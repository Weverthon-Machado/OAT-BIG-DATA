import pandas as pd

# ==============================
# 1. Ler os dados
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Criar frequência (caso não exista)
# ==============================
if 'Frequencia_Compra' not in df.columns:
    df['Frequencia_Compra'] = 1  # cada linha = 1 compra

# ==============================
# 3. Agrupar por cliente
# ==============================
cliente_segmentacao = df.groupby('Nome_Cliente').agg({
    'Valor_Total': 'sum',
    'Frequencia_Compra': 'sum'
}).reset_index()

# ==============================
# 4. Criar limites (quantis)
# ==============================
valor_limites = cliente_segmentacao['Valor_Total'].quantile([0.33, 0.67])
freq_limites = cliente_segmentacao['Frequencia_Compra'].quantile([0.33, 0.67])

# ==============================
# 5. Funções de categorização
# ==============================
def categorizar_valor(valor):
    if valor <= valor_limites.iloc[0]:
        return 'Baixo Valor'
    elif valor <= valor_limites.iloc[1]:
        return 'Médio Valor'
    else:
        return 'Alto Valor'

def categorizar_frequencia(freq):
    if freq <= freq_limites.iloc[0]:
        return 'Baixa Frequência'
    elif freq <= freq_limites.iloc[1]:
        return 'Média Frequência'
    else:
        return 'Alta Frequência'

# ==============================
# 6. Aplicar categorias
# ==============================
cliente_segmentacao['Categoria_Valor'] = cliente_segmentacao['Valor_Total'].apply(categorizar_valor)
cliente_segmentacao['Categoria_Frequencia'] = cliente_segmentacao['Frequencia_Compra'].apply(categorizar_frequencia)

# ==============================
# 7. Criar segmento final
# ==============================
cliente_segmentacao['Segmento'] = (
    cliente_segmentacao['Categoria_Valor'] + ' / ' +
    cliente_segmentacao['Categoria_Frequencia']
)

# ==============================
# 8. Exibir resultados
# ==============================
print("\nSegmentação de Clientes:")
print(cliente_segmentacao)

print("\nDistribuição por valor:")
print(cliente_segmentacao['Categoria_Valor'].value_counts())

print("\nDistribuição por frequência:")
print(cliente_segmentacao['Categoria_Frequencia'].value_counts())