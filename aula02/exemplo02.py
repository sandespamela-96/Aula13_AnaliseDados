import pandas as pd
import numpy as np

df_planilha_de_custo = pd.read_csv('./aula02/planilha_de_custos.csv')

print(df_planilha_de_custo.head())

# Preparando os dados
df_planilha_de_custo['Custo Total (R$)'] = (
    df_planilha_de_custo['Preco de Compra (R$)'] +
    (df_planilha_de_custo['Preco de Compra (R$)'] * df_planilha_de_custo['Imposto (%)'] / 100) +
    df_planilha_de_custo['Frete (R$)'] +
    df_planilha_de_custo['Taxa Operacional (R$)']
)

print('\n\nExibindo os Custos dos Produtos')
print(df_planilha_de_custo[['Produto', 'Custo Total (R$)']])

#Numpy
#Biblioteca p/ trabalhar com calculos no python

#Array Numpy - Ganho de performance
array_custo_total = np.array(df_planilha_de_custo['Custo Total (R$)'])
# print(array_custo_total)

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

print(f'Média: {media}')
print(f'Mediana: {mediana}')

#Obtendo quartis #uma das formas de dividir um conjunto de dados
q1 = np.quantile(array_custo_total, 0.25) #25% dos dados possuem valor menor ou igual a Q1
q2 = np.quantile(array_custo_total, 0.50) #custo central (mediana)
q3 = np.quantile(array_custo_total, 0.75) #75% dos dados estão abaixo de Q3 e 25% estão acima dele

print(f'\n\nQuartis: ')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')

print('\nProdutos com Mais Custos')
print(df_planilha_de_custo[df_planilha_de_custo['Custo Total (R$)'] > q3])

print('\nProdutos com Menos Custos')
print(df_planilha_de_custo[df_planilha_de_custo['Custo Total (R$)'] < q1])
