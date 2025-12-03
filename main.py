import secrets
import datetime
import time

def gerarSenha():
    char = "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz0123456789.,;:!?'…+-*/=%^~()[]{}<>@#$&_|\//"
    lista = list(char)
    novaLista = []
    i = 0
    while i <= 8:
        aleatorio = secrets.choice(lista)
        novaLista.append(aleatorio)
        i+=1
    senha = ''.join(novaLista)
    with open('./files/bd.txt','a',encoding='utf-8') as arquivo:
        token = arquivo.write(f"{senha}\n")
    return senha

def cadastro():
    while True:
        print('\nSEJA BEM VINDO AO CADASTRO\n')
        nome = input('Nome: ')
        senha = input('Senha: ')
        print('\nVerifique abaixo se está correto a suas informações: ')
        print(f'Nome: {nome}')
        print(f'Senha: {senha}')
        confirmacao = input('Está correto? (S/N)\n').upper()
        if confirmacao == 'S':
            with open('./files/bd.txt','a', encoding='utf-8') as arquivo:
                data = arquivo.write(f"\nData: {datetime.datetime.today().replace(microsecond=0)}\n")
                nome = arquivo.write(f'{nome}')
                senha = arquivo.write(f'\n{senha}\n')
            token_gerado = gerarSenha()
            return token_gerado
            break
        else:
            print('Volte novamente e refaça :/')
            continue
    return lista_cadastro

def logar():
    print('\nSEJA BEM VINDO AO LOGIN\n')
    while True:
        nomeL = input('Nome: ')
        senhaL = input('Senha: ')
        login_sucesso = False
        print()
        with open('./files/bd.txt','r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha_limpa = linha.strip()
                if linha_limpa == nomeL:
                    linha_senha = next(arquivo).strip()
                    if linha_senha == senhaL:
                        api_tempo()
                        login_sucesso = True
                        break
                    else:
                        continue
        if login_sucesso:
            break
        else:
            print('Suas credenciais estão erradas')
    return nomeL,senhaL

def verifica_token(tokenS,nomeL,senhaL):
   while True:
        token = tokenS
        token_efetuado = False
        with open('./files/bd.txt','r', encoding='utf-8')as arquivo:
            for linha in arquivo:
                linha_limpa = linha.strip()
                if linha_limpa == nomeL:
                    linha_senha = next(arquivo).strip()
                    if linha_senha == senhaL:
                        linha_token = next(arquivo).strip()
                        if linha_token == token:
                            print(f'\nSeja bem vindo a sua conta ^-^, {nomeL}\n')
                            print(f'Seu token é {linha_token}')
                            token_efetuado = True
                            break
                        else:
                            continue
        if token_efetuado:
            break
        else:
            print('Suas credenciais estao erradas')
            tokenS = input('Digite o token novamente: ')
            continue
  
def api_tempo():
    cont = 0
    while cont <= 11:
        time.sleep(0.7)
        print('.',end="", flush=True)
        cont+=1
    print()

# Programa Principal
#print(f'Senha: {senha}')
while True:
    print('+', '==' *13, '+')
    print('SISTEMA DE CADASTRO|LOGIN')
    print('0 - CADASTRO')
    print('1 - LOGAR')
    print('2 - SAIR ')
    print('+', '==' *13, '+')
    op = int(input('Digite a opção que deseja: '))
    
    if op == 0:
        token = cadastro()
        print('Aguarde a geração do token!')
        api = api_tempo()
        time.sleep(0.5)
        print(f'Seu token gerado: {token}')
        continue
        
    elif op == 1:
        nomeL,senhaL = logar()
        tokenS = input(f'Credenciais corretas,{nomeL} agora para finalizar o processo, insira o token: ')
        verifica_token(tokenS,nomeL,senhaL)
    elif op == 2:
        print('Saindo do sistema, até logo!')
        api_tempo()
        break
    else:
        print('Opção invalida,reinicie o programa!')
        api_tempo()
        break
        
   
   
