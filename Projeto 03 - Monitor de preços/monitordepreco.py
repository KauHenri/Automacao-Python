import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

tabela = pd.read_excel("produtos.xlsx")

# Inicializa o navegador (neste caso, o Chrome)
navegador = webdriver.Chrome()

dados_coletados = []

# Itera sobre cada linha da tabela
for index, row in tabela.iterrows():
    # Pega o nome do produto da coluna 'NomeDoProduto'
    produto = row['NomeDoProduto']
    
    # Acessa o Mercado Livre
    navegador.get("https://www.mercadolivre.com.br/")
    
    # Aguarda um momento para a página carregar completamente
    time.sleep(2)
    
    # Encontra a barra de pesquisa pelo ID, limpa, digita o nome do produto e pressiona Enter
    try:
        barra_pesquisa = navegador.find_element(By.ID, "cb1-edit")
        barra_pesquisa.clear()
        barra_pesquisa.send_keys(produto)
        barra_pesquisa.send_keys(Keys.ENTER)
        
        print(f"Pesquisando por: {produto}")

        # Aguarda 3 segundos para você ver o resultado antes de pesquisar o próximo item
        time.sleep(3)

        # Tenta encontrar o nome e o preço do primeiro produto
        try:
            # Encontra todos os contêineres de resultados de produtos
            resultados = navegador.find_elements(By.CSS_SELECTOR, "div.ui-search-result__wrapper")
            
            # Pega as palavras-chave do produto pesquisado
            palavras_chave = produto.lower().split()
            match_encontrado = False

            if resultados:
                # Itera sobre os resultados para encontrar o primeiro que corresponda às palavras-chave
                for resultado in resultados:
                    # Verifica se todas as palavras-chave estão no título do produto
                    try:
                        titulo_produto = resultado.find_element(By.CSS_SELECTOR, "h3.poly-component__title-wrapper").text.lower()
                    except:
                        # Se não conseguir encontrar o título, pula para o próximo resultado
                        continue

                    # Verifica se todas as palavras-chave estão no título do produto
                    if all(palavra in titulo_produto for palavra in palavras_chave):
                        print(f"  -> Produto encontrado: {titulo_produto.title()}")

                        preco_produto = resultado.find_element(By.CSS_SELECTOR, "div.poly-price__current span.andes-money-amount__fraction").text
                        # preco_produto = container_preco.find_element(By.CSS_SELECTOR, "span.andes-money-amount__fraction").text
                        
                        print(f"  -> Preço: R$ {preco_produto}")

                        # Armazena os dados coletados em uma lista
                        dados_coletados.append({
                            'Produto Pesquisado': produto,
                            'Nome do Produto': titulo_produto.title(),
                            'Preço': f"R$ {preco_produto}"
                        })

                        match_encontrado = True
                        break  # Sai do loop após encontrar o primeiro resultado correspondente
                
                if not match_encontrado:
                    print(f"  -> Nenhum resultado correspondente encontrado para '{produto}'.")
                    dados_coletados.append({
                        'Produto Pesquisado': produto,
                        'Nome do Produto': None,
                        'Preço': None
                    })
            else:
                print(f"  -> Nenhum resultado de produto encontrado para '{produto}'.")
            
        except Exception as e:
            print(f"  -> Não foi possível encontrar nome/preço para '{produto}'. A estrutura da página pode ter mudado. Erro: {e}")

        # Aguarda 2 segundos antes de ir para o próximo item
        # time.sleep(5)
        
    except Exception as e:
        print(f"Não foi possível encontrar a barra de pesquisa para o produto {produto}. Erro: {e}")

# Fecha o navegador ao final de todas as pesquisas
navegador.quit()

# Cria um DataFrame com os dados coletados
df_resultados = pd.DataFrame(dados_coletados)

# Salva os resultados em um novo arquivo Excel
df_resultados.to_excel("resultados_pesquisa.xlsx", index=False)

print("Pesquisa finalizada.")