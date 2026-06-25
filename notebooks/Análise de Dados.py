import pandas as pd

# 1. Importar os dados gerados
df = pd.read_csv('base_logistica_operacional.csv')

# Ajustar formatos de data
df['Data_Pedido'] = pd.to_datetime(df['Data_Pedido'])
df['Data_Entrega'] = pd.to_datetime(df['Data_Entrega'])

# 2. Engenharia de Dados (Criação de Variáveis)
# Lead time em dias (apenas para pedidos entregues)
df['Lead_Time_Real'] = (df['Data_Entrega'] - df['Data_Pedido']).dt.days

# Validar se foi entregue dentro do prazo combinado com o cliente
df['No_Prazo'] = df['Lead_Time_Real'] <= df['Dias_Prazo_Prometido']

# 3. Extração de KPIs para o Negócio
total_pedidos = len(df)
taxa_sucesso = (df[df['Status'] == 'Entregue'].shape[0] / total_pedidos) * 100

# OTIF: Status precisa ser entregue E estar no prazo
pedidos_otif = df[(df['Status'] == 'Entregue') & (df['No_Prazo'] == True)].shape[0]
otif_geral = (pedidos_otif / total_pedidos) * 100

print("=== INDICADORES CRÍTICOS DE PERFORMANCE ===")
print(f"Total de Pedidos Analisados: {total_pedidos}")
print(f"Taxa de Sucesso (Entregas Completas): {taxa_sucesso:.2f}%")
print(f"Indicador OTIF Geral da Operação: {otif_geral:.2f}%")

# 4. Agrupamento por Cidade (Análise Gerencial)
visao_cidades = df.groupby('Cidade_Destino').agg(
    Total_Pedidos=('ID_Pedido', 'count'),
    Faturamento_Total=('Valor_Pedido', 'sum'),
    Custo_Frete_Medio=('Custo_Frete', 'mean'),
    Lead_Time_Medio=('Lead_Time_Real', 'mean')
).reset_index()

print("\n=== PERFORMANCE POR CIDADE ===")
print(visao_cidades)