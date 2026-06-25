import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Configuração para garantir que os dados sejam os mesmos a cada execução
np.random.seed(42)
n_pedidos = 1000

# Parâmetros da simulação
cidades = ['Fortaleza', 'Maracanaú', 'Caucaia', 'Sobral', 'Juazeiro do Norte']
status_op = ['Entregue', 'Entregue', 'Entregue', 'Cancelado', 'Devolvido']

# Gerando datas de pedidos ao longo do primeiro trimestre de 2026
datas_pedido = [datetime(2026, 1, 1) + timedelta(days=int(np.random.randint(0, 90))) for _ in range(n_pedidos)]

dados = {
    'ID_Pedido': [f'PED-{1000+i}' for i in range(n_pedidos)],
    'Data_Pedido': datas_pedido,
    'Cidade_Destino': np.random.choice(cidades, n_pedidos, p=[0.4, 0.2, 0.15, 0.13, 0.12]),
    'Status': np.random.choice(status_op, n_pedidos, p=[0.88, 0.04, 0.04, 0.02, 0.02]),
    'Valor_Pedido': np.round(np.random.uniform(50, 3500, n_pedidos), 2),
    'Custo_Frete': np.round(np.random.uniform(15, 250, n_pedidos), 2),
    'Dias_Prazo_Prometido': np.random.randint(2, 8, n_pedidos)
}

df = pd.DataFrame(dados)

# Criando a data de entrega real baseada no prazo prometido
df['Data_Entrega'] = df.apply(
    lambda row: row['Data_Pedido'] + timedelta(days=int(np.random.randint(1, row['Dias_Prazo_Prometido'] + 3))) 
    if row['Status'] == 'Entregue' else np.nan, axis=1
)

# Salvar arquivo CSV localmente
df.to_csv('base_logistica_operacional.csv', index=False)
print("Base de dados 'base_logistica_operacional.csv' gerada com sucesso!")