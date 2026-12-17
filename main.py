import pandas as pd

ler = pd.read_excel(io="planilha_teste.xlsx",sheet_name='Clientes',
                    dtype={"ID Cliente": int,"Nome Completo": str,"E-mail": str,
                           "Telefone": str,"Data de Cadastro": object,"Cidade": str,"Situação": str},
                    engine='openpyxl')
    
def limpeza(df):
    limpo = df.drop_duplicates()
    limpo["Nome Completo"] = limpo["Nome Completo"].str.strip()
    limpo["Cidade"] = limpo["Cidade"].str.strip().str.lower()
    limpo["Data de Cadastro"] = pd.to_datetime(limpo["Data de Cadastro"],format="%d/%m/%Y")
    limpo.columns = limpo.columns.str.strip().str.lower().str.replace(pat={" " : "_" , "-" : "_"})
    return limpo

limpo = limpeza(ler)

print(list(limpo.columns))
print(limpo["nome_completo"], limpo["data_de_cadastro"])
print(limpo.head(7))