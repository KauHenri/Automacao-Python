# Pandas
# import pandas as pd

# tabela = pd.read_excel("Produtos.xlsx")

# # Atualizar o multiplicador
# tabela.loc[tabela["Tipo"] == "Serviço", "Multiplicador Imposto"] = 1.5

# # Fazer conta do preço base reais
# tabela["Preço Base Reais"] = tabela["Multiplicador Imposto"] * tabela["Preço Base Original"]

# # Salvar arquivo
# tabela.to_excel("ProdutosPandas.xlsx", index=False)

# print(tabela)

# Openpyxl
from openpyxl import Workbook, load_workbook

planilha = load_workbook("Produtos.xlsx")

aba_ativa = planilha.active

for celula in aba_ativa["C"]:
    # print(celula.value)
    if celula.value == "Serviço":
        linha = celula.row
        aba_ativa[f"D{linha}"] = 1.5

planilha.save("ProdutosOpenpy.xlsx")