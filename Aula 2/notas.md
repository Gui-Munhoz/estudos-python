# Aula 2: loops, listas e dicionários

## Loops

Um loop repete uma ação várias vezes. Em Python há dois tipos: `while` e `for`.

### while: repete enquanto a condição for verdadeira

```python
i = 0               # 1. começa o contador
while i < 3:        # 2. repete enquanto for verdade
    print("Meow!")
    i += 1          # 3. avança (o mesmo que i = i + 1)
```

- Sem o passo 3, a condição nunca fica falsa e o loop roda para sempre.
- Para parar um programa travado: Ctrl + C no terminal.

### for: repete para cada item de uma sequência

```python
for i in [0, 1, 2]:     # funciona, mas é trabalhoso
    print("Meow!")

for i in range(3):      # melhor: range(3) gera 0, 1, 2
    print("Meow!")

for _ in range(3):      # _ = "existe uma variável, mas não vou usá-la"
    print("Meow!")
```

- `range(n)` gera os números de 0 até n - 1, um de cada vez. Não é uma lista, mas no `for` funciona igual.

### while True + break: validar o que o usuário digita

```python
def main():
    n = get_number()
    for _ in range(n):
        print("Meow!")

def get_number():
    while True:                         # repete para sempre...
        n = int(input("Quantas vezes? "))
        if n > 0:
            break                       # ...até receber um número válido
    return n

main()
```

- `break` sai do loop na hora.
- `continue` pula para a próxima volta do loop.
- Dá para usar `return n` direto dentro do `if`, sem o `break`: o `return` também sai do loop (e da função).

## Listas

Uma lista guarda vários valores em ordem, entre colchetes `[]`.

```python
students = ["Harry", "Ron", "Hermione", "Draco"]
```

### Acessar pelo índice (começa em 0)

```python
print(students[0])    # Harry
print(students[1])    # Ron
print(students[-1])   # Draco  (o -1 é o último)
```

### Percorrer a lista

```python
for student in students:       # use nomes que façam sentido
    print(student)             # Harry, Ron, Hermione, Draco

for i in range(len(students)): # quando precisar do número da posição
    print(i + 1, students[i])  # 1 Harry, 2 Ron, 3 Hermione, 4 Draco
```

- `len(lista)` devolve o tamanho da lista (4 aqui).

## Dicionários

Um dicionário guarda pares `chave: valor`, entre chaves `{}`.

```python
students = {
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Hermione": "Gryffindor",
    "Draco": "Slytherin",       # quebrar linha depois da vírgula é opcional, só deixa legível
}
```

- Chave: `"Harry"`. Valor: `"Gryffindor"`.
- Comparação com Postgres: `students["Harry"]` é como `SELECT house FROM students WHERE name = 'Harry'`.

### Acessar pela chave

```python
print(students["Harry"])    # Gryffindor
```

- A chave vai entre aspas porque é um texto.
- `students[Harry]` (sem aspas) dá `NameError`: o Python procura uma variável chamada Harry, que não existe.

### Percorrer o dicionário

```python
for student in students:                         # o for passa pelas CHAVES
    print(student, "is in", students[student])   # Harry is in Gryffindor ...
```

## Lista de dicionários

Cada dicionário é um registro, como uma linha de tabela no Postgres.

```python
students = [
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell Terrier"},
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]

for student in students:
    print(student["name"], student["house"], student["patronus"])
```

- `None` representa ausência de valor. É o equivalente ao `NULL` do SQL.

## Exemplo do Mario: loops dentro de funções

### Coluna (vertical)

```python
def main():
    print_column(3)

def print_column(height):
    print("#\n" * height, end="")   # \n = quebra de linha; end="" evita uma linha extra no final

main()
```

### Linha (horizontal)

```python
def main():
    print_row(4)

def print_row(width):
    print("?" * width)              # texto * número repete o texto: ????

main()
```

### Quadrado: loop dentro de loop

```python
def main():
    print_square(3)

def print_square(size):
    for i in range(size):           # para cada linha...
        for j in range(size):       # ...imprime cada coluna
            print("#", end="")      # sem pular linha
        print()                     # pula linha ao terminar a linha

main()
```

Versão mais curta, reaproveitando a ideia da linha:

```python
def print_square(size):
    for _ in range(size):
        print("#" * size)
```

## Boas práticas desta aula

- Nomes de variáveis que digam o que guardam (`student`, não `x`).
- Dividir o problema em funções pequenas (`print_row`, `print_column`) e juntar no `main`.
- Usar `_` quando a variável do loop não for usada.
