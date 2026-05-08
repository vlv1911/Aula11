import pandas as pd

# importando dados csv.

df_dados = pd.read_csv('./aula11/base1.csv', sep=';')
print(df_dados.head())

print('\nMaior Preço: ')
print(df_dados['preco'].max())

print('\nMenor Preço: ')
print(df_dados['preco'].min())

print('\nMédia de Preços: ')
print(round(df_dados['preco'].mean(), 2)) #round(x, 2)

print('\nTotal de Preços: ')
print(df_dados['preco'].sum())