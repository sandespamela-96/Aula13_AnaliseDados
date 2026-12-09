# python -m venv venv
# $ source ./venv/Scripts/activate
# pip install -r requiriments.txt - para puxar arquivo anterior
# ou
# pip install pandas
# pip install openpyxl
import pandas as pd

# Recebendo os dados
df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')
# print(df_vendas.head(10)) # testando os dados

# Exibindo mais de uma série
print(df_vendas[['Faturamento Total (R$)']])

print('\n\nTotal do Faturamento')
print(f'Total: R$ {df_vendas['Faturamento Total (R$)'].sum()}')


print('\n\nMaior Valor de Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].max()}')


print('\n\nMenor Valor de Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].min()}')


print('\n\nMédia do Faturamento')
print(f'Valor: R$ {round(df_vendas['Faturamento Total (R$)'].mean(), 2)}')


print('\n\nProdutos com Nível de Satisfação Alto')
print(df_vendas[df_vendas['Satisfacao'] == "ALTO"])
