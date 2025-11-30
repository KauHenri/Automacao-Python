import os
import shutil
import stat
from tkinter.filedialog import askdirectory
import schedule
import time


# Função para remover restrição de somente leitura
def remover_somente_leitura(func, path, exc_info):
    os.chmod(path, stat.S_IWRITE)
    func(path)

# Escolher a pasta para ser feito o backup
caminho = askdirectory(title="Escolha a pasta")

# Escolher a pasta onde será feito o backup     
backup = askdirectory(title="Escolha onde será feito o backup")

def fazer_backup():
    print("Iniciando o backup...")  # Mensagem de depuração

    # Lista de arquivos na pasta de origem
    lista_arquivos = os.listdir(caminho)

    # Copiar os arquivos para backup
    for arquivo in lista_arquivos:
        caminho_arquivo = os.path.join(caminho, arquivo) # Cria um diretório completo para o arquivo
        caminho_backup = os.path.join(backup, arquivo)

        # Verificar se é um arquivo
        if os.path.isfile(caminho_arquivo):
            os.chmod(caminho_arquivo, stat.S_IWRITE) # Remove a restrição de somente leitura
            shutil.copy2(caminho_arquivo, caminho_backup) # Copia arquivo

        # Verificar se é um diretório
        elif os.path.isdir(caminho_arquivo):
            if os.path.exists(caminho_backup):
                shutil.rmtree(caminho_backup, onerror=remover_somente_leitura) # Remove o diretório de destino se ele ja existir
            shutil.copytree(caminho_arquivo, caminho_backup) # Copia diretório
    
    print("Backup concluído.")

# Agendar o backup para ser executado diariamente
schedule.every().day.at("08:00").do(fazer_backup)
schedule.every().day.at("23:00").do(fazer_backup)
# schedule.every().hour.do(fazer_backup)

# Loop para manter o script em execução
while True:
    schedule.run_pending()
    time.sleep(1)

