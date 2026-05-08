import pandas as pd 


dados = {
    "filme":["filme_1","filme_2","filme_3"],
    "lancamento":[1990,1991,1992],
    "genero":["Cult","Terror","Drama"]
}
#print(dados)
print(type(dados))

df_dados = pd.DataFrame(dados)
print(df_dados)

print("\nPrintando os Filmes: ")
print(df_dados["filme"])
print("\nPrintando Ano de lançamento: ")
print(df_dados["lancamento"])
print("\nPrintando Gêneros dos filmes: ")
print(df_dados["genero"])



 