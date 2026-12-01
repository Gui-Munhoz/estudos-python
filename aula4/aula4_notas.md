# Aula 4: bibliotecas (módulos e pacotes)

Biblioteca = código pronto que eu importo para não reinventar a roda.
- **Módulo**: um arquivo `.py` com funções (ex.: `random`, `statistics`, `sys`, `json`), já vem com o Python.
- **Pacote**: biblioteca de terceiros, instalada com `pip` a partir do [pypi.org](https://pypi.org) (ex.: `cowsay`, `requests`).

> ⚠️ Nunca dê ao meu arquivo o nome de um módulo (`random.py`, `statistics.py`, `json.py`, `requests.py`). O `import` passa a carregar o MEU arquivo em vez da biblioteca, e nada funciona.

## import x from

```python
import random                      # importa o módulo inteiro
coin = random.choice(["cara", "coroa"])

from random import choice          # importa só a função
coin = choice(["cara", "coroa"])   # não precisa escrever random.

from random import choice, randint # várias funções de uma vez
```

- `import random` deixa claro de onde vem cada função (`random.choice`). É o mais legível.
- `from ... import ...` encurta, mas cuidado para não ter duas funções com o mesmo nome.

## random

```python
import random

random.choice(["cara", "coroa"])   # sorteia um item da lista
random.randint(1, 10)              # inteiro de 1 a 10, INCLUINDO o 1 e o 10

cards = ["A", "2", "3", "J", "Q", "K"]
random.shuffle(cards)              # embaralha a PRÓPRIA lista
for card in cards:
    print(card)                    # uma carta por linha
print(cards)                       # a lista inteira em uma linha
```

- `shuffle` altera a lista original e devolve `None`. Errado: `cards = random.shuffle(cards)` (cards vira `None`).

## statistics

```python
import statistics
print(statistics.mean([100, 90]))  # 95  (média)
```

- Também tem `median` (mediana), `mode` (moda) e `stdev` (desvio padrão).
- Comparação com SQL: `mean` ≈ `AVG()`.

## Argumentos de linha de comando (sys.argv)

Argumentos são as palavras que eu escrevo **depois do nome do arquivo** no terminal:

```bash
python nome.py Guilherme
```

`sys.argv` é uma **lista** com tudo o que foi digitado:

| Índice | Valor |
|---|---|
| `sys.argv[0]` | `nome.py` (o próprio arquivo) |
| `sys.argv[1]` | `Guilherme` (o primeiro argumento) |

### Sem argumento = IndexError

```python
import sys

try:
    print("Olá, o meu nome é", sys.argv[1])
except IndexError:
    print("Sem argumentos")
```

### Melhor: conferir o tamanho com len e sair com sys.exit

```python
import sys

if len(sys.argv) < 2:
    sys.exit("Sem argumentos")       # encerra o programa com a mensagem
elif len(sys.argv) > 2:
    sys.exit("Muitos argumentos")

print("Olá, o meu nome é", sys.argv[1])   # só chega aqui se estiver tudo certo
```

- `sys.exit` para o programa na hora; por isso não precisa de `else`.
- `len(sys.argv)` conta o nome do arquivo também: 1 argumento = tamanho 2.

### Vários argumentos: fatiar a lista (slice)

```python
import sys

if len(sys.argv) < 2:
    sys.exit("Sem argumentos")

for arg in sys.argv[1:]:             # do índice 1 até o fim (pula o nome do arquivo)
    print("Olá, o meu nome é", arg)
```

| Slice | Significado |
|---|---|
| `lista[1:]` | do índice 1 até o fim |
| `lista[:2]` | do início até o índice 1 (o 2 não entra) |
| `lista[1:3]` | índices 1 e 2 |
| `lista[-1]` | o último item |

## Pacotes de terceiros com pip

```bash
pip install cowsay
```

- No Windows, se o `pip` não for reconhecido: `py -m pip install cowsay`.
- Boa prática: instalar dentro de um ambiente virtual (`python -m venv .venv`) e listar os pacotes em `requirements.txt`.

```python
import cowsay
import sys

if len(sys.argv) == 2:
    cowsay.trex("Olá, " + sys.argv[1])
```

## APIs com requests e json

API = um endereço na internet que devolve dados (geralmente em JSON) em vez de uma página.

```python
import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit("Uso: python itunes.py <termo de busca>")

response = requests.get(
    "https://itunes.apple.com/search",
    params={"entity": "song", "limit": 50, "term": sys.argv[1]},
)
response.raise_for_status()          # dá erro se a API respondeu com falha (ex.: 404, 500)

dados = response.json()              # transforma o JSON em dicionário Python
print(json.dumps(dados, indent=2))   # mostra o JSON formatado, para eu entender a estrutura

for result in dados["results"]:      # "results" é uma lista de dicionários
    print(result["trackName"])
```

- `requests.get(url, params=...)`: o `params` monta o `?entity=song&term=...` e trata espaços e acentos sozinho. Melhor que concatenar com `+`.
- `response.json()` devolve um dicionário: acesso com `dados["chave"]`, como na aula 2.
- `json.dumps(..., indent=2)` só serve para visualizar.
- Termo com espaço no terminal vai entre aspas: `python itunes.py "pink floyd"`.
- Para o ETL: é exatamente este fluxo (extrair da API → dicionário → transformar → gravar no Postgres).

## Meu próprio módulo

```python
# sayings.py
def main():
    hello("mundo")

def hello(name):
    print(f"Olá, {name}")

if __name__ == "__main__":
    main()
```

```python
# say.py
import sys
from sayings import hello

hello(sys.argv[1])
```

- `if __name__ == "__main__":` faz o `main()` rodar só quando executo `python sayings.py` direto, e não quando outro arquivo importa o `sayings`.
- Usar isso em todo arquivo daqui para frente (vai ser necessário nos testes da aula 5).

## Boas práticas desta aula

- Ler a documentação do módulo (docs.python.org) antes de usar.
- Validar `sys.argv` com `len` antes de acessar os índices.
- Nunca nomear arquivo igual a módulo.
- Usar `params` no `requests` e conferir o status da resposta.
