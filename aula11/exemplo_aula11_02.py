import pandas as pd 

# Importando os dados csv.

df_dados = pd.read_csv('./aula11/base1.csv', sep=';')
print(df_dados.head())

print('\nMaior preço:')
print(df_dados["preco"].max())

print('\nMenor preço:')
print(df_dados["preco"].min())

print('\nPreço médio:')
print(round(df_dados["preco"].mean(), 2))

print('\nTotal dos preços:')
print(df_dados["preco"].sum())