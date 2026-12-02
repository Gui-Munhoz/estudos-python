#File I/O escrever programas para ler e escrever arquivos é uma habilidade essencial em Python. 
#Abaixo estão alguns exemplos de como realizar operações básicas de leitura e escrita de arquivos.

#Lista: 

#names = []
#chamamos uma lista para armazenar os nomes digitados pelo usuário. 
# Em seguida, usamos um loop for para solicitar que o usuário digite três nomes. Cada nome digitado é adicionado à lista names usando o método append(). Por fim, imprimimos uma mensagem de boas-vindas ao último nome digitado.
#for _ in range(3):

#    name = input("Digite um nome: ")
    # Append é um método de lista em Python que adiciona um elemento ao final da lista. 
    # No caso do código fornecido, o método append() é usado para adicionar o nome digitado pelo usuário à lista names. 
    # A linha names.append(name) adiciona o valor da variável name à lista names, 
    # permitindo que todos os nomes digitados sejam armazenados na lista para uso posterior.
#    names.append(name)
#for name in sorted(names):
#    print(f"Bem-vindo(a), {name}!")

# Como salvar os nomes em um arquivo de texto:

#name = input("Digite um nome: ")
# função open() é usada para abrir um arquivo em Python.Usamos o argumento "w" 
# para indicar que queremos abrir o arquivo em modo de escrita (write mode) ou a para append.
#file = open("names.txt", "a")
#função write() é usada para escrever o conteúdo da variável name no arquivo.
#file.write(f"{name}\n")
#função close() é usada para fechar o arquivo após a escrita. 
# Isso é importante para garantir que todas as alterações sejam salvas corretamente e liberar recursos do sistema.
#file.close()

# vamos usar o with open() para abrir o arquivo e escrever os nomes digitados pelo usuário.

#name = input("Digite um nome: ")
# função whith open() é usada para abrir um arquivo em Python. Usamos o argumento "a"
#with open("names.txt", "a") as file:
    # função write() é usada para escrever o conteúdo da variável name no arquivo.
#    file.write(f"{name}\n")
# Isso é importante para garantir que todas as alterações sejam salvas corretamente e liberar recursos do sistema.
#file.close()

# Vamos ler os nomes salvos no arquivo de texto e exibir uma mensagem de boas-vindas para cada nome.
#with open("names.txt", "r") as file:
    # função readlines() é usada para ler todas as linhas do arquivo e armazená-las em uma lista.
#    names = file.readlines()
    # função strip() é usada para remover os caracteres de nova linha (\n) do final de cada nome.
#    names = [name.strip() for name in names]
    # função sorted() é usada para ordenar a lista de nomes em ordem alfabética.
#    for name in sorted(names):
#        print(f"Bem-vindo(a), {name}!")

# mais consiso
# Vamos ler os nomes salvos no arquivo de texto e exibir uma mensagem de boas-vindas para cada nome.
#with open("names.txt", "r") as file:
#    for line in file:
#        print(f"Bem-vindo(a), {line.strip()}!")

# de uma forma mais concisa, podemos ler os nomes salvos no arquivo de texto e exibir uma mensagem de boas-vindas para cada nome em uma única linha de código.
#names = []

#with open("names.txt", "r") as file:
#    for line in file:
#        names.append(line.strip())

#for name in sorted(names):
#    print(f"Bem-vindo(a), {name}!")

# Ler um arquivo csv no python é uma tarefa comum, especialmente quando se trabalha com dados tabulares.
# O módulo csv da biblioteca padrão do Python fornece funcionalidades para ler e escrever arquivos CSV de forma eficiente.

# Abaixo está um exemplo de como ler um arquivo CSV usando o módulo csv, dividindo os dados em colunas e armazenando-os em uma lista de dicionários.

#with open("names.csv", "r") as file:
#    for line in file:
#        row = line.rstrip().split(",")
#        print(f"{row[0]} is in {row[1]}")

# criamos um dicionário vazio para armazenar os nomes e cidades lidos do arquivo CSV. 
# Em seguida, usamos um loop for para iterar sobre cada linha do arquivo, dividindo a linha em duas partes 
# (nome e cidade) usando o método split(). Em seguida, criamos um dicionário com as chaves "nome" e "cidade" 
# e adicionamos esse dicionário à lista nomes usando o método append(). 
# Por fim, usamos a função sorted() para ordenar a lista de dicionários nomes com base no valor da chave "nome" 
# e imprimimos uma mensagem indicando a cidade de cada nome.
#nomes = []

#with open("names.csv") as file:
#    for line in file:
#        nome, cidade = line.rstrip().split(",")
#        nome = {"nome": nome, "cidade": cidade}
#        nomes.append(nome)
# usamos a função sorted() para ordenar a lista de dicionários nomes com base no valor da chave "nome".
#def get_nome(nome):
#    return nome["nome"]
# retorna o valor da chave "nome" do dicionário nome, que é usado como critério de ordenação na função sorted().
#for nome in sorted(nomes, key=get_nome):
#    print(f"{nome['nome']} deve ser de {nome['cidade']}")

# traz o csv como lista usando o reader do módulo csv, 
# que é mais eficiente e legível do que dividir manualmente as linhas do arquivo.
#import csv

#csv_nomes = []

#with open("names.csv") as file:
#    reader = csv.reader(file)
#    for nome, cidade in reader:
#        csv_nomes.append({"nome": nome, "cidade": cidade})

#for nome_cidade in sorted(csv_nomes, key=lambda nome: nome["nome"]):
#    print(f"{nome_cidade['nome']} deve ser de {nome_cidade['cidade']}")

# podemos usar o dictreader do módulo csv para ler o arquivo CSV e armazenar os dados em uma lista de dicionários,
# onde cada dicionário representa uma linha do arquivo CSV, com as chaves correspondentes aos nomes das colunas.

import csv

nomes = []

with open("names.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        nomes.append({"nome": row["nome"], "cidade": row["cidade"]})

for nome_cidade in sorted(nomes, key=lambda nome: nome["nome"]):
    print(f"{nome_cidade['nome']} deve ser de {nome_cidade['cidade']}")