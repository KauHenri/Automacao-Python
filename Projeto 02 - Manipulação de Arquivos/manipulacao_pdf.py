import PyPDF2
import re
import tabula
from tkinter.filedialog import askopenfilename

# Abre um pop-up para escolher o arquivo
arquivo_caminho = askopenfilename(title="Escolha o arquivo", filetypes=[("PDF files", "*.pdf")])

if arquivo_caminho:
    # Fazer a leitura do pdf
    with open(arquivo_caminho, 'rb') as arquivo:
        pdf = PyPDF2.PdfReader(arquivo)

        # Pega o número de páginas
        paginas = len(pdf.pages)
        print(f"Número de páginas: {paginas}")

        # Lê a primeira página completa
        page1 = pdf.pages[2]
        texto = page1.extract_text()
        print(texto)

    # Ler tabelas
    tabelas = tabula.read_pdf(arquivo_caminho, pages="all")
    for i, tabela in enumerate(tabelas):
        print(f"Tabela {i+1}:")
        print(f"{tabela}\n")
else:
    print("Nenhum arquivo selecionado.")