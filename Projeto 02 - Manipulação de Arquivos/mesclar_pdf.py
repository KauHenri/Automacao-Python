import PyPDF2
import os
import tkinter as tk
from tkinter import filedialog

def mesclar_pdfs(lista_arquivos, arquivo_saida):
    mesclador = PyPDF2.PdfMerger()

    for arquivo in lista_arquivos:
        with open(arquivo, 'rb') as pdf:
            mesclador.append(pdf)

    with open(arquivo_saida, 'wb') as saida:
        mesclador.write(saida)

    print(f"PDFs mesclados com sucesso em: {arquivo_saida}")

# Exemplo de uso
if __name__ == "__main__":
    # Cria uma janela raiz do tkinter, mas a esconde
    root = tk.Tk()
    root.withdraw()

    # Abre a janela para selecionar os arquivos PDF
    arquivos = filedialog.askopenfilenames(
        title="Selecione os arquivos PDF para mesclar",
        filetypes=[("Arquivos PDF", "*.pdf")]
    )

    # Se o usuário selecionou arquivos, pede o nome do arquivo de saída
    if arquivos:
        saida = filedialog.asksaveasfilename(
            title="Salvar arquivo mesclado como...",
            defaultextension=".pdf",
            filetypes=[("Arquivos PDF", "*.pdf")]
        )
        
        # Se o usuário definiu um nome de saída, executa a mesclagem
        if saida:
            # Converte a tupla de arquivos em uma lista
            mesclar_pdfs(list(arquivos), saida)
        else:
            print("Operação cancelada: nenhum arquivo de saída especificado.")
    else:
        print("Operação cancelada: nenhum arquivo de entrada selecionado.")