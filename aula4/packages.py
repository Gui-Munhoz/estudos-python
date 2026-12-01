# baixar pacotes de terceiros com pip de sites como pypi.org
# vamos baixar o cowsay, que é um pacote que imprime uma vaca dizendo alguma coisa, 
# podemos instalar com o comando pip install cowsay
#import cowsay
#import sys

#if len(sys.argv) == 2:
#    cowsay.trex("Olá, " + sys.argv[1])

# python também permite instalar apis de terceiros, como o requests, que é uma biblioteca para fazer requisições HTTP,
# podemos instalar com o comando pip install requests
# vamos fazer um exemplo de requisição para a API do iTunes, que retorna informações sobre músicas, filmes, etc.

import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit("Uso: python packages.py <url>")
# usamos o requests com o método get para fazer uma requisição GET para a API do iTunes, passando o termo de busca como parâmetro na URL.
response = requests.get("https://itunes.apple.com/search?entity=song&term=" + sys.argv[1])

# vamos usar o json.dumps para formatar a resposta da API em um formato legível, com indentação de 2 espaços conforme documentação do json.
print(json.dumps(response.json(), indent=2)) 

