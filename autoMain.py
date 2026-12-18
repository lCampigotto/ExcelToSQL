import pandas as pd

def lerPlanilha(caminho):
    leitura = pd.read_excel(caminho, sheet_name=None, engine='openpyxl')
    return leitura

def limpezaGenerica(planilha):
    limpa = planilha.drop_duplicates()
    limpa.columns = limpa.columns.str.strip().str.lower().str.replace(pat={" ": "_", "-": "_", r"\W": ""}, regex=True)
    return limpa

def limpezaEspecifica(tabela, nome):
    if nome == "Clientes":
        tabela["nome_completo"] = tabela["nome_completo"].str.strip()
        tabela["cidade"] = tabela["cidade"].str.strip().str.lower()
        tabela["data_de_cadastro"] = pd.to_datetime(tabela["data_de_cadastro"], format="%d/%m/%Y")
    if nome == "Pedidos":
        tabela["produto"] = tabela["produto"].str.lower()
        tabela["valor_unitário_r"] = pd.to_numeric(
            tabela["valor_unitário_r"].astype(str).str.replace(",", ".", regex=False))
        tabela["data_do_pedido"] = pd.to_datetime(tabela["data_do_pedido"], format="%d/%m/%Y")
    return tabela

def processarTabs(tabs):
    limpas = {}
    for nome, tabela in tabs.items():
        limpa = limpezaGenerica(tabela)
        limpa = limpezaEspecifica(limpa, nome)
        limpas[nome] = limpa
        print(nome, list(limpa.columns))
        print(limpa.dtypes)
    return limpas

leitura = lerPlanilha("planilha_teste2.xlsx")
processo = processarTabs(leitura)

from conection import engine

def Injetar(tabelas):
    for nome, df in tabelas.items():
        df.to_sql(name=nome.lower(), con=engine, if_exists='append', index=False)

Injetar(processo)