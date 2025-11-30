import os
from tkinter.filedialog import askdirectory

# Abre pop-up para escolher a pasta
caminho = askdirectory(title="Selecione a pasta")

# Lista de arquivos
lista_arquivos = os.listdir(caminho)

# Referencia de qual arquivo vai para cada pasta
locais = {
    "imagens": [".png", ".jpg"],
    "planilhas": [".xlsx"],
    "pdfs": [".pdf"],
    "texto": [".txt"],
}

for arquivo in lista_arquivos:
    nome, extensao = os.path.splitext(f"{caminho}/{arquivo}")
    for pasta in locais:
        if extensao in locais[pasta]:
            if not os.path.exists(f"{caminho}/{pasta}"):
                os.mkdir(f"{caminho}/{pasta}")
            os.rename(f"{caminho}/{arquivo}", f"{caminho}/{pasta}/{arquivo}")

