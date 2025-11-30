from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
servico = Service(ChromeDriverManager().install())

# Abrir navegador
navegador = webdriver.Chrome(service=servico, options=chrome_options)

# Acessar um site
navegador.get("https://www.hashtagtreinamentos.com/curso-python?utm_source=site&utm_medium=home&utm_content=home-card&utm_campaign=programacao&conversion=lpy22-abr-25")

# Colocar em tela cheia
navegador.maximize_window()

# Selecionar um elemento
navegador.find_element('xpath', '//*[@id="firstname"]').send_keys("kauã") # .click()
navegador.find_element('id', 'email').send_keys("kauasilv095@gmail.com")
navegador.find_element('id', 'phone').send_keys("38992611077")
navegador.find_element('xpath', '//*[@id="_form_2475_submit"]').click()

botao_quero_clicar = navegador.find_element('class name', 'elementor-button-text')

# dar scroll(colocar elemento na tela)
navegador.execute_script('arguments[0].scrollIntoView({block: "center"})', botao_quero_clicar)

# opção 1: espera manual
# time.sleep(3)

# opção 2: espera dinâmica
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

espera = WebDriverWait(navegador, 20)

espera.until(EC.element_to_be_clickable(botao_quero_clicar))
botao_quero_clicar.click()
