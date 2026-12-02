names = []
#chamamos uma lista para armazenar os nomes digitados pelo usuário. 
# Em seguida, usamos um loop for para solicitar que o usuário digite três nomes. Cada nome digitado é adicionado à lista names usando o método append(). Por fim, imprimimos uma mensagem de boas-vindas ao último nome digitado.
for _ in range(3):

    name = input("Digite um nome: ")
    # Append é um método de lista em Python que adiciona um elemento ao final da lista. 
    # No caso do código fornecido, o método append() é usado para adicionar o nome digitado pelo usuário à lista names. 
    # A linha names.append(name) adiciona o valor da variável name à lista names, 
    # permitindo que todos os nomes digitados sejam armazenados na lista para uso posterior.
    names.append(name)
for name in sorted(names):
    print(f"Bem-vindo(a), {name}!")
