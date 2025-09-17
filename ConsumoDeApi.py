import requests

# 1 Requisição GET em formato XML
def consulta_cep_xml(cep):
    url = f'https://viacep.com.br/ws/{cep}/xml/'
    r = requests.get(url)
    if r.status_code == 200:
        print(f'\n[XML] CEP {cep}:\n{r.text}')
    else:
        print(f'\n[ERRO] CEP {cep} - Código: {r.status_code}')

# 2 Consultar 5 CEPs sequenciais
def consulta_ceps_sequenciais(cep_inicial):
    print('\n[CONSULTA DE 5 CEPS SEQUENCIAIS]')
    for i in range(cep_inicial, cep_inicial + 5):
        url = f'https://viacep.com.br/ws/{i}/json/'
        r = requests.get(url)
        if r.status_code == 200:
            print(f'\nCEP {i}:')
            print(r.json())
        else:
            print(f'CEP {i} - Erro na requisição.')

# 3 Consulta por endereço
def consulta_por_endereco(estado, cidade, rua):
    url = f'https://viacep.com.br/ws/{estado}/{cidade}/{rua}/json/'
    r = requests.get(url)
    if r.status_code == 200:
        print(f'\n[CONSULTA POR ENDEREÇO: {rua}]')
        for item in r.json():
            print(item)
    else:
        print('Erro na consulta por endereço.')

# 4 Testar URL inválida
def consulta_url_invalida():
    url = 'https://viacep.com.br/abc/'
    r = requests.get(url)
    print('\n[URL INVÁLIDA]')
    print('Código de retorno:', r.status_code)
    print('Texto da resposta:\n', r.text)

# 5 Salvar resultado da busca em arquivo
def salvar_busca_google(termo_busca, nome_arquivo='resultado_google.html'):
    r = requests.get('http://www.google.com/search', params={'q': termo_busca})
    if r.status_code == 200:
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            f.write(r.text)
        print(f'\n[RESULTADO SALVO EM ARQUIVO] {nome_arquivo}')
    else:
        print('Erro ao buscar no Google.')

# Execução dos testes
if __name__ == '__main__':
    print('\n=== ATIVIDADE PRÁTICA - CONSUMO DE API ===')

    # Atividade 1
    consulta_cep_xml('30140071')

    # Atividade 2
    consulta_ceps_sequenciais(30140071)

    # Atividade 3
    consulta_por_endereco('MG', 'Belo Horizonte', 'Rua dos Aimores')

    # Atividade 4
    consulta_url_invalida()

    # Atividade 5
    salvar_busca_google('elson de abreu')
