import pandas as pd

#Recebendo os dados
df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
# print(df_vendas.head(10)) #teste ok

# quantas unidades foram vendidas no período? OK
print('\n\nUnidades Vendidas no Período')
print(f'Total {df_vendas['Unidades Vendidas'].sum()}')

# calcular a média de preços dos produtos OK
print('\n\nMédia de Preços dos Produtos')
print(f'Média R$ {round(df_vendas['Preco por Unidade (R$)'].mean())}')

# identificar o maior valor e o menor valor de faturamento OK
print('\n\nMaior Valor de Faturamento')
print(f'Valor R$ {df_vendas['Faturamento Total (R$)'].max()}')

print('\n\nMenor Valor de Faturamento')
print(f'Valor R$ {df_vendas['Faturamento Total (R$)'].min()}')

# expor os produtos que receberam avaliações baixas dos clientes OK
print('\n\nProdutos com Nível de Satisfação Baixo')
print(df_vendas[df_vendas['Satisfacao'] == "BAIXO"])

# exibir apenas os produtos com faturamento acima da média OK
print('\n\nProdutos com Faturamento Acima da Média')
media_faturamento = df_vendas['Faturamento Total (R$)'].mean()
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media_faturamento])