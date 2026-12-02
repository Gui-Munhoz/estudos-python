# Aula 6: arquivos (File I/O) e CSV

Ler e escrever arquivos permite que os dados sobrevivam depois que o programa termina (até aqui, tudo ficava só na memória).

## Lista com append (revisão)

```python
names = []

for _ in range(3):
    name = input("Digite um nome: ")
    names.append(name)          # append = adiciona ao FINAL da lista

for name in sorted(names):      # sorted = devolve uma cópia em ordem alfabética
    print(f"Bem-vindo(a), {name}!")
```

## Escrever em arquivo

### Modos do open

| Modo | O que faz | Cuidado |
|---|---|---|
| `"r"` | Lê (é o padrão se eu não passar nada) | Erro se o arquivo não existir |
| `"w"` | Escreve do zero | **Apaga tudo** que já estava no arquivo |
| `"a"` | Acrescenta no final (append) | Cria o arquivo se não existir |

### Jeito manual (open + close)

```python
name = input("Digite um nome: ")
file = open("names.txt", "a")
file.write(f"{name}\n")     # \n = quebra de linha; sem ele, os nomes ficam grudados
file.close()                # fecha e garante que foi salvo
```

### Jeito recomendado: with

```python
name = input("Digite um nome: ")
with open("names.txt", "a", encoding="utf-8") as file:
    file.write(f"{name}\n")
```

- O `with` **fecha o arquivo sozinho** ao sair do bloco, mesmo se der erro. Não precisa de `file.close()`.
- `encoding="utf-8"`: no Windows, sem isso, nomes com acento (ç, ã, é) podem dar erro ou sair errado. Usar sempre.

## Ler arquivo de texto

### Ler linha por linha (o mais simples)

```python
with open("names.txt", encoding="utf-8") as file:
    for line in file:
        print(f"Bem-vindo(a), {line.strip()}!")   # strip tira o \n do final
```

### Ler, guardar e ordenar

```python
names = []

with open("names.txt", encoding="utf-8") as file:
    for line in file:
        names.append(line.strip())

for name in sorted(names):
    print(f"Bem-vindo(a), {name}!")
```

### List comprehension (forma curta de montar uma lista)

```python
names = [line.strip() for line in file]
# é o mesmo que o for + append acima, em uma linha
```

## CSV (valores separados por vírgula)

### Jeito manual com split

```python
with open("names.csv", encoding="utf-8") as file:
    for line in file:
        nome, cidade = line.rstrip().split(",")
        print(f"{nome} deve ser de {cidade}")
```

- `rstrip()` tira o `\n` da direita; `split(",")` corta em cada vírgula e devolve uma lista.
- Problema: se um valor tiver vírgula dentro (`"Number Four, Privet Drive"`), o `split` corta no lugar errado. Por isso existe o módulo `csv`, que entende valores entre aspas.

### Lista de dicionários + ordenar por uma chave

```python
nomes = []

with open("names.csv", encoding="utf-8") as file:
    for line in file:
        nome, cidade = line.rstrip().split(",")
        nomes.append({"nome": nome, "cidade": cidade})

def get_nome(pessoa):
    return pessoa["nome"]

for pessoa in sorted(nomes, key=get_nome):
    print(f"{pessoa['nome']} deve ser de {pessoa['cidade']}")
```

- `key=` diz ao `sorted` **por qual valor ordenar**: ele chama `get_nome` para cada item e ordena pelo resultado.
- Usar nomes diferentes para coisas diferentes: `nome` (o texto) e `pessoa` (o dicionário). Reaproveitar o mesmo nome confunde.

### lambda: função de uma linha, sem nome

```python
for pessoa in sorted(nomes, key=lambda pessoa: pessoa["nome"]):
    ...
```

- `lambda pessoa: pessoa["nome"]` é o mesmo que a função `get_nome`, escrita direto onde é usada.
- Ordem inversa: `sorted(nomes, key=..., reverse=True)`.
- Comparação com SQL: `sorted(..., key=lambda p: p["nome"])` ≈ `ORDER BY nome`.

### csv.reader: cada linha vira LISTA (CSV sem cabeçalho)

```python
import csv

nomes = []

with open("names.csv", encoding="utf-8") as file:
    reader = csv.reader(file)
    for nome, cidade in reader:          # separar a lista pega os VALORES
        nomes.append({"nome": nome, "cidade": cidade})
```

### csv.DictReader: cada linha vira DICIONÁRIO (CSV com cabeçalho)

O CSV precisa ter os nomes das colunas na primeira linha:

```
nome,cidade
Guilherme,Canoas
Francielle,Canoas
```

```python
import csv

nomes = []

with open("names.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:                   # UMA variável: recebe o dicionário inteiro
        nomes.append({"nome": row["nome"], "cidade": row["cidade"]})
```

- A chave em `row["..."]` tem que ser **idêntica** ao cabeçalho (maiúsculas contam).
- Vantagem: o código não depende da ordem das colunas (como `SELECT nome, cidade` em vez de `SELECT *`).

### Erro que eu cometi: misturar as duas versões

```python
reader = csv.DictReader(file)
for nome, cidade in reader:     # ERRADO: separar um dicionário pega as CHAVES
```

Resultado: "nome deve ser de cidade" repetido. Regra:

| Leitor | Cada linha vira | No for |
|---|---|---|
| `csv.reader` | lista | `for nome, cidade in reader:` |
| `csv.DictReader` | dicionário | `for row in reader:` + `row["nome"]` |

## Escrever CSV

```python
import csv

with open("names.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["nome", "cidade"])
    writer.writerow({"nome": "Guilherme", "cidade": "Canoas"})
```

- `csv.writer` escreve listas (`writer.writerow(["Guilherme", "Canoas"])`); `csv.DictWriter` escreve dicionários.
- `newline=""`: no Windows, sem isso aparece uma linha em branco entre cada registro.
- O módulo coloca aspas sozinho quando o valor tem vírgula.

## Comparação com Postgres

| Python | Postgres |
|---|---|
| Ler CSV com `DictReader` | `COPY tabela FROM 'arquivo.csv' CSV HEADER` |
| CSV sem cabeçalho com `csv.reader` | `COPY ... CSV` (sem `HEADER`) |
| `sorted(..., key=lambda p: p["nome"])` | `ORDER BY nome` |
| `None` | `NULL` |

## Boas práticas desta aula

- Sempre `with open(...)`, nunca esquecer arquivo aberto.
- Sempre `encoding="utf-8"` no Windows; `newline=""` ao escrever CSV.
- Cuidado com `"w"`: apaga o arquivo.
- Para CSV, usar o módulo `csv` em vez de `split(",")`.
