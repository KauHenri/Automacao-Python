import os
from tkinter.filedialog import askdirectory
from datetime import datetime

# Abre pop-up para escolher a pasta
caminho = askdirectory(title="Selecione a pasta")

def renomear_arquivos(caminho, novo_nome_padrao):
    # Lista os arquivos na pasta
    arquivos = os.listdir(caminho) 
    data_atual = datetime.now().strftime("%d-%m-%Y")

    for i, nome_arquivo in enumerate(arquivos, start=1):
        # Remover os espaços
        nome_sem_espaço = nome_arquivo.replace(" ", "_")

        # Criar o novo nome do arquivo 
        novo_nome = f"{novo_nome_padrao}_{data_atual}_atv{i}{os.path.splitext(nome_sem_espaço)[1]}"
        
        # Caminho completo do arquivo antigo e novo
        caminho_antigo = os.path.join(caminho, nome_arquivo)
        caminho_novo = os.path.join(caminho, novo_nome)
        
        # Renomeia o arquivo
        os.rename(caminho_antigo, caminho_novo)

novo_nome_padrao = "aula"
renomear_arquivos(caminho, novo_nome_padrao)

