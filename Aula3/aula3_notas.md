# Aula 3: exceções (try e except)

Quando o usuário faz algo que o programa não previa, o Python gera uma **exceção** (um erro) e o programa quebra. Com `try` e `except` eu **trato** esse erro: o programa não quebra e segue outro caminho.

> Tratar erro ≠ testar código. Testes automáticos são outro assunto (aula 5, pytest).

## Erros comuns

| Erro | Quando acontece | Exemplo |
|---|---|---|
| `SyntaxError` | O código está escrito errado; nem chega a rodar | Faltar um `)` ou um `:` |
| `IndentationError` | Espaços de indentação errados | 3 espaços em vez de 4 |
| `ValueError` | O valor tem o tipo certo, mas não serve | `int("gato")` |
| `NameError` | Usar uma variável que não existe | `print(x)` antes de criar o `x` |

`SyntaxError` e `IndentationError` eu corrijo no código. `ValueError` e outros erros de execução eu trato com `try`/`except`.

## try e except

```python
try:
    x = int(input("Qual é o x? "))
    print(f"x é {x}")
except ValueError:
    print("x não é um inteiro válido.")
```

- `try`: tenta executar o bloco.
- `except ValueError`: se der esse erro, executa este bloco em vez de quebrar.
- Capture só o erro que espero (`except ValueError:`). Um `except:` sozinho esconde bugs de verdade.

## else: o que roda só quando NÃO houve erro

```python
try:
    x = int(input("Qual é o x? "))
except ValueError:
    print("x não é um inteiro válido.")
else:
    print(f"x é {x}")
```

- Por que não colocar o `print` depois do bloco? Se o usuário digitar algo inválido, o `int()` falha, o `x` nunca recebe valor e o `print` dá `NameError`. Se digitar `5`, funcionaria; o problema só aparece no caso inválido.
- O `else` resolve: ele só roda quando o `try` deu certo.
- Regra prática: no `try` fica só a linha que pode falhar.

## Loop: perguntar de novo até a entrada ser válida

```python
while True:
    try:
        x = int(input("Qual é o x? "))
    except ValueError:
        print("x não é um inteiro válido.")
    else:
        break
print(f"x é {x}")
```

- `while True` repete para sempre; `break` sai quando a conversão deu certo.

## Versão em função (o jeito usado nos exercícios)

```python
def main():
    x = get_int("Qual é o x? ")
    print(f"x é {x}")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass


main()
```

- `return` dentro do `try` já sai do loop e da função: não precisa de `break` nem de `else`.
- `pass` = "não faça nada". Aqui ele ignora o erro em silêncio e o loop pergunta de novo.
- O parâmetro `prompt` deixa a função reutilizável com qualquer pergunta.

## Comparação com Postgres (PL/pgSQL)

```sql
BEGIN
    valor := 'gato'::int;
EXCEPTION
    WHEN invalid_text_representation THEN
        RAISE NOTICE 'não é um inteiro válido';
END;
```

| PL/pgSQL | Python |
|---|---|
| `BEGIN ...` | `try:` |
| `EXCEPTION WHEN <erro> THEN` | `except <Erro>:` |
| `invalid_text_representation` | `ValueError` |

## Boas práticas desta aula

- Tratar só o erro esperado, nunca um `except:` genérico.
- Deixar no `try` só o que pode falhar; o resto vai no `else` ou depois.
- Encapsular a validação em uma função (`get_int`) e reaproveitar.
