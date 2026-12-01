# vamos gerar as estatísticas de uma lista de números usando o módulo statistics do Python.
# o módulo statistics contém funções para calcular a média, mediana, moda, variância e desvio padrão de uma lista de números.
#usamos o import statistics para importar o módulo statistics.
#import statistics
#função mean() do módulo statistics para calcular a média de uma lista de números (dentro do []).
#print(statistics.mean([100,90]))

#Comand-line arguments, que permite passar argumentos para o programa através da linha de comando.
#no terminal, podemos colocar argumentos depois do nome do programa, separados por espaço. Por exemplo, 
# no programa for statistics.py, podemos executar o programa assim:

# python statistics.py sys

# o sys é um argumento que será passado para o programa. podemos ver a documentação do sys no link https://docs.python.org/3/library/sys.html
# o sys é um módulo que contém funções e variáveis que podem ser usadas para manipular o ambiente de execução do Python.
# vamos trazer o sys.argv, onde trazemos o argumento de rodar o programa, após o nome do programa para printar na tela


#import sys

#print("olá, o meu nome é", sys.argv[1])
# python .\stastistics.py Guilherme vai mostrar a frase olá, meu nome é Guilherme pois o Guilherme é o primeiro argumento

# se colocar nada, vai dar erro IndexError: list index out of range onde o programa tenta acessar uma lista que não existe
# para resolver isso, precisamos colocar uma exceção com try

#import sys
##try:
#    print("olá, o meu nome é", sys.argv[1])
#except IndexError:
#    print("Sem argumentos")

#Refinando o comando com um if para pegar mais erros

#import sys
# quando tiver menos de um argumento, usa o len para numerar cada argumento escrito no comando
#if len(sys.argv) < 2:
#    print("Sem Argumentos")
# se tiver mais que um argumento dá outro erro
#elif len(sys.argv) > 2
#    print("Muitos Argumentos")

# se tudo estiver correto mostre a frase correta
#else:
#    print("olá, o meu nome é", sys.argv[1])

#Podemos tirar o else colocando a função sys.exit que terminara o comando quando a condição estiver TRUE
import sys

if len(sys.argv) < 2:
# se entrar aqui termina o comando de rodar
    sys.exit("Sem Argumentos")
elif len(sys.argv) > 2:
# se entrar aqui termina o comando de rodar
    sys.exit("Muitos Argumentos")
# não precisamos o else pois só vai rodar o print se não entrar nas condições acima
print("olá, o meu nome é", sys.argv[1])