import pandas as pd 

dados = {
    "cargos":["assistente","auxiliar","gerente"],
    "salarios":[2500,1000,7500]
}

#"python".capitalize()

print(dados)
print(type(dados))

# usando o pandas
df_dados = pd.DataFrame(dados)
print(df_dados)

print("\nPrintando os Cargos: ")
print(df_dados["cargos"])
print("\nPrintandos os Salários: ")
print(df_dados["salarios"])