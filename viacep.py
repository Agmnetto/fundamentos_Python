#Autor: Álvaro Netto
#projeto: uso de dicionário no consumo de API

#requisição HTTP - GET
import requests 

#imput de dados no CEP
CEP = input('digite seu CEP(somente números)')


#acesso ao URL
Url = f'https://viacep.com.br/ws/18035290/json/'
resposta = requests.get(Url)
dados = resposta.json()
#Print
