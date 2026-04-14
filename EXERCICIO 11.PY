import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# ==============================
# 1. Ler dados
# ==============================
df = pd.read_csv(r'E:\Users\wever\OAT - BIG DATA\sales.csv')

# ==============================
# 2. Converter data
# ==============================
df['Data'] = pd.to_datetime(df['Data'], errors='coerce')

# Remover valores inválidos
df = df.dropna(subset=['Data', 'Valor_Total'])

# ==============================
# 3. Agrupar por mês (melhor prática)
# ==============================
vendas_mensais = df.groupby(
    pd.Grouper(key='Data', freq='MS')
)['Valor_Total'].sum().reset_index()

# ==============================
# 4. Criar variável tempo
# ==============================
vendas_mensais['Tempo'] = range(len(vendas_mensais))

# ==============================
# 5. Modelo
# ==============================
X = vendas_mensais[['Tempo']]
y = vendas_mensais['Valor_Total']

modelo = LinearRegression()
modelo.fit(X, y)

# ==============================
# 6. Previsão
# ==============================
ultimo_mes = vendas_mensais['Tempo'].max()
proximo_mes = pd.DataFrame({'Tempo': [ultimo_mes + 1]})

previsao = modelo.predict(proximo_mes)[0]

# ==============================
# 7. Próxima data
# ==============================
ultima_data = vendas_mensais['Data'].max()
proxima_data = ultima_data + pd.DateOffset(months=1)

# ==============================
# 8. Gráfico
# ==============================
plt.figure(figsize=(10, 5))

plt.plot(vendas_mensais['Data'], vendas_mensais['Valor_Total'], marker='o')
plt.plot([ultima_data, proxima_data],
         [vendas_mensais['Valor_Total'].iloc[-1], previsao],
         linestyle='--')

plt.scatter(proxima_data, previsao)

plt.title('Previsão de Vendas')
plt.xlabel('Data')
plt.ylabel('Valor')
plt.xticks(rotation=45)
plt.grid()

plt.tight_layout()
plt.show()

# ==============================
# 9. Resultado
# ==============================
print(f"Previsão para {proxima_data.strftime('%m/%Y')}: R$ {previsao:,.2f}")