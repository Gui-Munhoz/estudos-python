import json
import requests

def main():
    data, valor = cotacao_dolar() 
    print (f"Cotação do Dólar: {valor} - Data: {data}")


def cotacao_dolar():
    cotacao = requests.get("https://api.bcb.gov.br/dados/serie/bcdata.sgs.10813/dados/ultimos/1?formato=json")
    cotacao.raise_for_status()
    dados = cotacao.json()
    #print((json.dumps(dados, indent=2))) 
    cotacaodia = (dados[0]['data'])
    cotacaodolar = (dados[0]['valor'])
    return cotacaodia, cotacaodolar

main()