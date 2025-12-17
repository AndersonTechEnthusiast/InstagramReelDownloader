from tqdm import tqdm
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
from colorama import Fore
from time import sleep as durma
import psutil
from os.path import exists as existe
from os import makedirs as criar
from os.path import abspath as caminho_absoluto
from os.path import join as juntar
import os
from os import listdir as listar_diretorios
from os.path import isfile as e_arquivo
from re import fullmatch as correspondencia_total
from shutil import rmtree as deletar
import instaloader
import random
import pyfiglet
Title = pyfiglet.figlet_format("InstagramReelDownloader",font="slant")
print(Fore.GREEN+f"{Title}"+Fore.WHITE)
####################################################################################################################################################
# INÍCIO DO SISTEMA
####################################################################################################################################################
system_mensagem = {
    'UDP':Fore.WHITE+'Em qual das '+Fore.LIGHTBLACK_EX+'Unidades de Processamento '+Fore.WHITE+': ', # Unidade de Processamento
    'core':Fore.WHITE+'Nome da '+Fore.YELLOW+'Pasta (core)'+Fore.WHITE+': ', # Pasta que será criada no Projeto
    'bin':Fore.WHITE+'Nome da '+Fore.YELLOW+'Pasta (bin)'+Fore.WHITE+': ', # Pasta que será criada na Unidade de Processamento
    'site':Fore.WHITE+'Link da '+Fore.GREEN+'URL'+Fore.WHITE+': ', # URL do site que será acessado no Google Chrome
    'Email':Fore.WHITE+'E-mail do seu '+Fore.BLUE+'Facebook '+Fore.WHITE+'que esteja conectado ao seu '+Fore.MAGENTA+'Instagram'+Fore.WHITE+': ', # Email para Login do usuário
    'Senha':Fore.WHITE+'Senha do seu '+Fore.BLUE+'Facebook '+Fore.WHITE+'que esteja conectado ao seu '+Fore.MAGENTA+'Instagram'+Fore.WHITE+': ',# Senha para Login do usuário
    'Usuario':Fore.WHITE+'Email do seu '+Fore.MAGENTA+'Instagram'+Fore.WHITE+': ',
    'Senha_Usuario':Fore.WHITE+'Senha do seu '+Fore.MAGENTA+'Instagram'+Fore.WHITE+': '
}
####################################################################################################################################################
# ERRORS PARA UTILIZAÇÃO 
####################################################################################################################################################
errors = {
    'errors_UDP':Fore.RED+'Error'+Fore.LIGHTBLACK_EX+' A Unidade de Processamento selecionada '+Fore.RED+'não existe'+Fore.WHITE+' , por favor , tente novamente\n',
    'errors_core_exists_true':Fore.RED+'Error'+Fore.YELLOW+' A Pasta (Core) '+Fore.RED+'já existe'+Fore.WHITE+' , por favor , tente novamente com outro nome\n',
    'errors_core_string_not_accept':Fore.RED+''+Fore.YELLOW+' A Pasta (Core) '+Fore.RED+'não foi aceita pelas diretrizes'+Fore.WHITE+' , verifique se o nome da Pasta (Core) tem espaços em brancos ou caracteres especiais , tente novamente\n',
    'errors_core_string_null_true':Fore.RED+''+Fore.YELLOW+' A Pasta (Core) '+Fore.RED+'não pode ser constituida por um nome vazio '+Fore.WHITE+' , tente novamente com um nome valido por favor\n',
    'errors_bin_exists_true':Fore.RED+'Error'+Fore.YELLOW+' A Pasta (Bin) '+Fore.RED+'já existe'+Fore.WHITE+' , por favor , tente novamente com outro nome\n',
    'errors_bin_string_not_accept':Fore.RED+''+Fore.YELLOW+' A Pasta (Bin) '+Fore.RED+'não foi aceita pelas diretrizes'+Fore.WHITE+' , verifique se o nome da Pasta (Core) tem espaços em brancos ou caracteres especiais , tente novamente\n',
    'errors_bin_string_null_true':Fore.RED+''+Fore.YELLOW+' A Pasta (Bin) '+Fore.RED+'não pode ser constituida por um nome vazio '+Fore.WHITE+' , tente novamente com um nome valido por favor\n',
    'errors_link_url_null':Fore.RED+''+Fore.GREEN+' A URL '+Fore.RED+'não pode ser nula , por favor tente novamente\n',
    'errors_email_not_null':Fore.RED+''+Fore.WHITE+' O E-mail do'+Fore.BLUE+' facebook'+Fore.WHITE+' para logar em seu '+Fore.MAGENTA+' Instagram '+Fore.RED+'não pode ser nulo , por favor tente novamente\n',
    'errors_senha_not_null':Fore.RED+''+Fore.WHITE+' A Senha do'+Fore.BLUE+' facebook'+Fore.WHITE+' para logar em seu '+Fore.MAGENTA+' Instagram'+Fore.RED+' não pode ser nula , por favor tente novamente\n',
    'errors_user_not_null':Fore.RED+''+Fore.WHITE+' O E-mail do'+Fore.MAGENTA+' Instagram '+Fore.RED+'não pode ser nulo , por favor tente novamente\n',
    'errors_senha_user_not_null':Fore.RED+''+Fore.WHITE+' A Senha do'+Fore.MAGENTA+' Instagram'+Fore.RED+' não pode ser nula , por favor tente novamente\n',
}
####################################################################################################################################################
# COLETA DE DADOS DAS UNIDADES DE PROCESSAMENTO DO COMPUTADOR DO USUÁRIO 
####################################################################################################################################################
UDPs_from_user = psutil.disk_partitions() # puxa todas as Unidades de Processamento do Usuário para ele ter de selecionar depois
UDPs_for_user_select = {} # criação de uma array associativa para alocar chaves para cada Unidade de Processamento encontrada e puxada do computador do usuário para que assim possamos dar ao usuário a capacidade de escolher qual Unidade de Processamento ele escolher através das chaves alocadas em cada Unidade de Processamento
for i in range(len(UDPs_from_user)): 
    UDPs_for_user_select[i + 1] = UDPs_from_user[i].device # como por convenção , as arrays iniciam-se no [0] , adiciono um '+1' para que ao invés do usuário ter que escolher entre [0] e [1] em caso de duas Unidades de Processamento 'C:/' e 'D:/' ele possa escolher entre [1] e [2] , para ficar de melhor entendimento para o usuário
########################################################################################################################################################################################################################################################################################################
# MOSTRANDO AO USUÁRIO TODAS AS UNIDADES DE PROCESSAMENTO QUE ELE TEM PARA QUE ELE POSSA ESCOLHER UMA EM QUE ELE POSSA ESTAR UTILIZANDO PARA A ALOCAÇÃO E DOWNLOADS DOS DADOS DO GOOGLE EXTERNO
########################################################################################################################################################################################################################################################################################################
for i in UDPs_for_user_select:
    print(f"Pressione [{i}] para selecionar a Unidade de Processamento: {UDPs_for_user_select[i]}")
####################################################################################################################################################
# CRIAÇÃO DE FUNÇÃO DE EXIBIÇÃO DE MENSAGEM PARA A COLETA DE DADOS DO USUÁRIO 
####################################################################################################################################################
def exibir_mensagem(value):
    for i in value:
        print(f"{i}",end="",flush=True)
        durma(0.05)
    return input("")
####################################################################################################################################################
# COLETA DE INFORMAÇÕES DO USUARIO
####################################################################################################################################################
UDP = exibir_mensagem(system_mensagem['UDP'])
CORE = exibir_mensagem(system_mensagem['core'])
BIN = exibir_mensagem(system_mensagem['bin'])
SITE = exibir_mensagem(system_mensagem['site'])
# USER = exibir_mensagem(system_mensagem['Usuario'])
# SENHA_USER = exibir_mensagem(system_mensagem['Senha_Usuario'])
EMAIL = exibir_mensagem(system_mensagem['Email'])
SENHA = exibir_mensagem(system_mensagem['Senha'])
####################################################################################################################################################
# FUNÇÕES DE VERIFICAÇÕES DE INTEGRIDADE E SEGUIMENTO DE DIRETRIZES DOS DADOS FORNECIDOS PELO USUÁRIO
####################################################################################################################################################
# ->VERIFICAÇÕES
def V_UDP(key,values):
    key = int(key)
    if key in values: # se a chave (dado pelo usuário) existe dentro da Array
        return True # retorne True
    else: # senão
        return False # retorne Falso
def V_CORE(value):
    
    # Verifica se não é vazia primeiro
    if not value.strip():
        feedback = {'status':False,'Error':'null'}
        return feedback
    
    # Verifica não corresponde a regra
    if not correspondencia_total(r'^[A-Za-z0-9_]+$',value):
        feedback = {'status':False,'Error':'diretrizes'}
        return feedback
    
    # Verifica se existe
    if existe(value): # se o valor existir
        feedback = {'status':False,'Error':'Pasta'} # retorne False (a Pasta já existe)
        return feedback
    
    feedback = {'status':True,'Error':None}
    
    return feedback
def V_BIN(value,udp):
    
    # Verifica se não é vazia primeiro
    if not value.strip():
        feedback = {'status':False,'Error':'null'}
        return feedback
    
    # Verifica se não corresponde a regra
    if not correspondencia_total(r'^[A-Za-z0-9_]+$',value):
        feedback = {'status':False,'Error':'diretrizes'}
        return feedback
    
    # junta o nome da pasta (value) com a Unidade de Processamento selecionada pelo usuário
    caminho = juntar(udp,value)
    
    # Verifica se existe
    if existe(caminho):
        feedback = {'status':False,'Error':'Pasta'}
        return feedback
    
    # pega o caminho absoluto do elemento
    absoluto_caminho = caminho_absoluto(caminho)
    
    feedback = {'status':True,'Error':None,'Pasta':absoluto_caminho}
    
    return feedback
def V_SITE(value):
    if str(value).startswith("http://www.instagram.com/") or str(value).startswith("https://www.instagram.com/"):
        return True
    else:
        return False
def V_EMAIL(value):
    if value == "" or not value or len(value) < 11:
        return False
    else:
        return True
def V_SENHA(value):
    if value == "" or not value or len(value) < 8:
        return False
    else:
        return True
# -> EXECUÇÕES
def E_CORE(value):
    return criar(value)
def E_BIN(value,dir,dados):
    dir = int(dir)
    UDP_selected = dados[dir]
    caminho = juntar(UDP_selected,value)
    return criar(caminho)
def E_PATH(value,dir,dados):
    dir = int(dir)
    UDP_selected = dados[dir]
    caminho = juntar(UDP_selected,value)
    if existe(caminho):
        return caminho_absoluto(caminho)
def CMD_START_GOOGLE_FILES(value,dir,dados):
    dir = int(dir)
    UPDs_selected = dados[dir]
    caminho = juntar(UPDs_selected,value)
    return os.system(f'start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --user-data-dir="{caminho}"')
def CMD_START_DELETE_GOOGLES_WINDOW():
    return os.system(f'start "" taskkill /F /IM chrome.exe')
####################################################################################################################################################
# CRIAÇÃO DE FUNÇÃO DE EXIBIÇÃO DE ERRORS PARA O USUÁRIO 
####################################################################################################################################################
def exibir_errors(value):
    for i in value:
        print(f"{i}",end="",flush=True)
        durma(0.05)
####################################################################################################################################################
# APLICAÇÕES DE FUNÇÕES 
####################################################################################################################################################
while not V_UDP(UDP,UDPs_for_user_select):
    exibir_errors(errors['errors_UDP'])
    UDP = exibir_mensagem(system_mensagem['UDP'])
while not V_CORE(CORE)['status']:
    if V_CORE(CORE)['Error'] == 'null':
        exibir_errors(errors['errors_core_string_null_true'])
        CORE = exibir_mensagem(system_mensagem['core'])
    elif V_CORE(CORE)['Error'] == 'diretrizes':
        exibir_errors(errors['errors_core_string_not_accept'])
        CORE = exibir_mensagem(system_mensagem['core'])
    elif V_CORE(CORE)['Error'] == 'Pasta':
        exibir_errors(errors['errors_core_exists_true'])
        CORE = exibir_mensagem(system_mensagem['core'])
while not V_BIN(BIN,UDP)['status']:
    if V_BIN(BIN)['Error'] == 'null':
        exibir_errors(errors['errors_bin_string_null_true'])
        BIN = exibir_mensagem(system_mensagem['bin'])
    elif V_BIN(BIN)['Error'] == 'diretrizes':
        exibir_mensagem(errors['errors_bin_string_not_accept'])
        BIN = exibir_mensagem(system_mensagem['bin'])
    elif V_BIN(BIN)['Error'] == 'Pasta':
        exibir_errors(errors['errors_bin_exists_true'])
        BIN = exibir_mensagem(system_mensagem['bin'])
while not V_SITE(SITE):
    exibir_errors(errors['errors_link_url_null'])
    SITE = exibir_mensagem(system_mensagem['site'])
# while not V_EMAIL(USER):
#     exibir_errors(errors['errors_user_not_null'])
#     USER = exibir_mensagem(system_mensagem['Usuario'])
# while not V_SENHA(SENHA_USER):
#     exibir_errors(errors['errors_senha_user_not_null'])
#     SENHA_USER = exibir_mensagem(system_mensagem['Senha_Usuario'])
while not V_EMAIL(EMAIL):
    exibir_errors(errors['errors_email_not_null'])
    EMAIL = exibir_mensagem(system_mensagem['Email'])
while not V_SENHA(SENHA):
    exibir_errors(errors['errors_senha_not_null'])
    SENHA = exibir_mensagem(system_mensagem['Senha'])
####################################################################################################################################################
# CRIAÇÃO DA PASTA CRIADA PELO USUÁRIO
####################################################################################################################################################
E_CORE(CORE)
E_BIN(BIN,UDP,UDPs_for_user_select)
####################################################################################################################################################
# INCIALIZAÇÃO DO GOOGLE CHROME EXTERNAMENTE
####################################################################################################################################################
CMD_START_GOOGLE_FILES(BIN,UDP,UDPs_for_user_select)
durma(10)
CMD_START_DELETE_GOOGLES_WINDOW()
durma(10)
####################################################################################################################################################
# FUNÇÕES DO DRIVER  
####################################################################################################################################################
def botao_enter_with_facebook(nav):
    while True:
        try:
            elemento = nav.find_element(By.XPATH , "//span[contains(text() , 'Entrar com o Facebook')]")
            elemento.click()
            break
        except:
            print("elemento não encontrado , esperando mais 1 segundo")
            durma(1)
def email_input_instagram(nav,value):
    contador = 0
    while True:
        try:
            elemento = nav.find_element(By.XPATH , "//input[@type='text'][contains(@class , 'inputtext')][@name='email'][@id='email']")
            elemento.click()
            for i in str(value):
                elemento.send_keys(i)
                durma(1)
            break
        except:
            durma(1)
            print("elemento não encontrado , esperando mais 1 segundo...")
            contador = contador + 1
            if contador == 10:
                while True:
                    try:
                        elemento = nav.find_element(By.XPATH , "//input[contains(@class ,'x1i10hfl')][@id='_r_3_'][@type='text'][@name='email']")
                        elemento.click()
                        for i in str(value):
                            elemento.send_keys(i)
                            durma(1)
                        break
                    except:
                        print("elemento não encontrado , esperando mais 1 segundo...")
                        durma(1)
                contador = 0
def senha_input_instagram(nav,value):
    contador = 0
    while True:
        try:
            elemento = nav.find_element(By.XPATH , "//input[@type='password'][contains(@class ,'inputtext')][@name='pass'][@id='pass']")
            elemento.click()
            for i in str(value):
                elemento.send_keys(i)
                durma(1)
            break
        except:
            durma(1)
            print("elemento não encontrado , esperando mais 1 segundo...")
            contador = contador + 1
            if contador == 10:
                contador = 0
                while True:
                    try:
                        elemento = nav.find_element(By.XPATH , "//input[contains(@class , 'x1i10hfl')][@id='_r_6_'][@type='password'][@name='pass']")
                        elemento.click()
                        for i in str(value):
                            elemento.send_keys(i)
                            durma(1)
                        break
                    except:
                        print("elemento não encontrado , esperando mais 1 segundo...")
                        durma(1)
                contador = 0
def botao_input_instagram(nav):
    while True:
        try:
            elemento = nav.find_element(By.XPATH , "//button[contains(@class,'_42ft')][@id='loginbutton'][@name='login']")
            elemento.click()
            break
        except:
            durma(1)
def close_popup_first_instagram(nav):
    contador = 0
    while True:
        try:
            elemento = nav.find_element(By.XPATH , "//div[contains(text() , 'OK')]")
            elemento.click()
            break
        except:
            print("elemento não encontrado , esperando mais 1 segundo...")
            durma(1)
            contador = contador + 1
            if contador == 10:
                break
def enter_in_my_profile_instagram(nav,value):
    nav.get(value)
    contador = 0
    while True:
        try:
            elemento = nav.find_element(By.XPATH, "//div[contains(text() , 'Agora não')]")
            elemento.click()
            break
        except:
            print("elemento não encontrado , esperando mais 1 segundo...")
            durma(1)
            contador = contador + 1
            if contador == 10:
                break
def verifify_url_my_profile_instagram(nav,value1,value2,value3):
    atual = nav.current_url
    contador = 0
    elemento_not_follow = False
    while "#" in str(atual) and not elemento_not_follow:
        while True:
            try:
                elemento = nav.find_element(By.XPATH , "//div[contains(text() , 'Entrar')]")
                elemento.click()
                break
            except:
                print("elemento não encontrado , esperando mais 1 segundo...")
                durma(1)
                contador = contador + 1
                if contador == 10:
                    print("Terminando elemento não encontrado")
                    break
        contador = 0
        while True:
            try:
                elemento = nav.find_element(By.XPATH , "//span[contains(text() , 'Continuar')]")
                elemento.click()
                break
            except:
                print("elemento não encontrado , esperando mais 1 segundo...")
                durma(1)
                contador = contador + 1
                if contador == 10:
                    print("Terminando elemento não encontrado")
                    break
        contador = 0
        while True:
            try:
                elemento = nav.find_element(By.XPATH , "//button[contains(@class , '_42ft')][@name='__CONFIRM__'][@type='submit']")
                elemento.click()
                break
            except:
                print("elemento não encontrado , esperando mais 1 segundo...")
                durma(1)
                contador = contador + 1
                if contador == 10:
                    print("Terminando Elemento não encontrado")
                    break
        contador = 0
        while True:
            try:
                elemento = nav.find_element(By.XPATH , "//span[contains(text() , 'Entrar com o Facebook')]")
                elemento.click()
                break
            except:
                print("elemento não encontrado , esperando mais 1 segundo...")
                durma(1)
                contador = contador + 1
                if contador == 10:
                    print("Terminado Elemento não encontrado")
                    break
        contador = 0
        while True:
            try:
                elemento_1 = nav.find_element(By.XPATH , "//input[@type='text'][contains(@class , 'inputtext')][@name='email'][@id='email']")
                if elemento_1:
                    for i in str(value1):
                        elemento_1.send_keys(i)
                        durma(1)
                    elemento_2 = nav.find_element(By.XPATH , "//input[@type='password'][contains(@class ,'inputtext')][@name='pass'][@id='pass']")
                    if elemento_2:
                        for i in str(value2):
                            elemento_2.send_keys(i)
                            durma(1)
                        elemento_3 = nav.find_element(By.XPATH , "//button[contains(@class,'_42ft')][@id='loginbutton'][@name='login']")
                        if elemento_3:
                            elemento_3.click()    
                            break
            except:
                print("elemento não encontrado , esperando mais 1 segundo...")
                durma(1)
                contador = contador + 1
                if contador == 10:
                    print("Terminado Elemento Não Encontrado")
                    break
        contador = 0
        while True:
            try:
                elemento = nav.find_element(By.XPATH , "//div[contains(text() , 'Agora não')]")
                elemento.click()
                elemento_not_follow = True
                break
            except:
                print("elemento não encontrado , esperando mais 1 segundo...")
                durma(1)
                contador = contador + 1
                if contador == 10:
                    print("Terminando elemento não encontrado")
                    break
        contador = 0
        if elemento_not_follow:
            break
    
    nav.get(str(value3))
def get_all_posts_links(nav):
    posts = set()  # Usa set para evitar duplicados
    ultima_altura = 0
    sem_mudanca = 0
    
    while True:
        # Pega os reels atuais
        elementos = nav.find_elements(By.XPATH, "//a[contains(@href, '/reel/')]")
        
        # Adiciona os novos links ao set
        for elemento in elementos:
            href = elemento.get_attribute('href')
            if href:
                posts.add(href)
        
        print(f"Reels coletados até agora: {len(posts)}")
        
        # Faz scroll até o final da página
        nav.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        
        # Espera carregar mais conteúdo
        durma(2)
        
        # Pega a altura atual da página
        nova_altura = nav.execute_script("return document.body.scrollHeight")
        
        # Se a altura não mudou, conta
        if nova_altura == ultima_altura:
            sem_mudanca += 1
            print(f"Altura não mudou ({sem_mudanca}/3)")
            
            # Se não mudou 3 vezes seguidas, chegou ao fim
            if sem_mudanca >= 3:
                print("Chegou ao final da página!")
                break
        else:
            sem_mudanca = 0  # Reset o contador
        
        ultima_altura = nova_altura
    
    return list(posts)
####################################################################################################################################################
# EXECUÇÃO DO SISTEMA DO CHROME
####################################################################################################################################################
# -> options do sistema
posts = []
options = Options()
options.add_argument("--disable-notifications")
options.add_argument(f"--user-data-dir={E_PATH(BIN,UDP,UDPs_for_user_select)}")
print(f"{E_PATH(BIN,UDP,UDPs_for_user_select)}")
options.add_argument("--profile-directory=Default")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--remote-debugging-port=9222")
servico = Service(r"D:\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=servico,options=options)
driver.get("https://www.instagram.com/")
botao_enter_with_facebook(driver)
email_input_instagram(driver,EMAIL)
senha_input_instagram(driver,SENHA)
botao_input_instagram(driver)
close_popup_first_instagram(driver)
####################################################################################################################################################
# APLICAÇÃO DA URL 
####################################################################################################################################################
enter_in_my_profile_instagram(driver,SITE)
verifify_url_my_profile_instagram(driver,EMAIL,SENHA,SITE)
####################################################################################################################################################
# COLETA DE DADOS DO INSTAGRAM 
####################################################################################################################################################
for i in get_all_posts_links(driver):
    posts.append(i)
####################################################################################################################################################
# SAIR DO NAVEGADOR
####################################################################################################################################################
driver.quit()
####################################################################################################################################################
# DOWNLOADS DOS VIDEOS DO INSTAGRAM COLETADOS
####################################################################################################################################################
# Cria o objeto do instaloader
L = instaloader.Instaloader()

# L.login(USER, SENHA_USER)

for numero, url in enumerate(posts, 1):
    print(f"({numero}/{len(posts)}) Baixando: {url}")
    try:
        # Pega o código do reel da URL
        codigo = url.split('/')[-2]
        
        # Baixa o post
        post = instaloader.Post.from_shortcode(L.context, codigo)
        L.download_post(post, target=CORE)
        
        print(f"✓ Vídeo {numero} baixado!\n")
        
    except Exception as erro:
        print(f"✗ Erro no vídeo {numero}: {erro}\n")
    
    # Delay aleatório para evitar bloqueio
    if numero < len(posts):  # Não espera no último
        espera = random.uniform(8, 15)  # Entre 8-15 segundos
        print(f"⏳ Aguardando {espera:.1f}s antes do próximo...\n")
        durma(espera)

print("✅ Todos os downloads concluídos!")

####################################################################################################################################################
# FUNÇÕES DE EXCLUSÕES DE PASTAS JÁ EXISTENTES PARA NÃO LOTAR O CACHE DO USUÁRIOS
####################################################################################################################################################
def D_CORE(value):
    return deletar(value)
def D_BIN(value,dir,dados):
    dir = int(dir)
    UDP_selected = dados[dir]
    caminho = juntar(UDP_selected,value)
    return deletar(caminho)
####################################################################################################################################################
# APLICAÇÃO DE FUNÇÕES PARA A DELEÇÃO DE PASTAS PARA NÃO ENCHER O CACHE DO USUÁRIO
####################################################################################################################################################
durma(10)
# D_CORE(CORE)
durma(5)
D_BIN(BIN,UDP,UDPs_for_user_select)
####################################################################################################################################################
# QUANTOS DERÃO CERTO
####################################################################################################################################################
files_downloads = []
for i in listar_diretorios(CORE):
    caminho_do_arquivo = juntar(CORE , i)
    file_split = str(caminho_do_arquivo).strip().split("/")
    name_file = str(file_split[len(file_split) - 1]).split(".")
    extension = str(name_file[len(name_file) - 1])
    if extension.lower() == "mp4":
        if e_arquivo(caminho_do_arquivo):
            files_downloads.append(caminho_do_arquivo)

fix = len(posts)
vol = len(files_downloads)

def math(a,b):
    porcentagem = (a / b) * 100
    if int(porcentagem) < b:
        return Fore.RED+str(int(porcentagem))+'% '+Fore.WHITE+'| videos baixados com sucesso !!!'
    elif int(porcentagem) >= b:
        return Fore.GREEN+str(int(porcentagem))+'% '+Fore.WHITE+'| videos baixados com sucesso !!!'
    
print(f"{math(vol,fix)}")