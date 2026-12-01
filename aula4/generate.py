# trazer uma função do módulo random

#import random
#coin = random.choice(["cara", "coroa"]) # retorna aleatoriamente "cara" ou "coroa"
#print(coin)

# podemos usar o from para importar apenas uma função do módulo random, assim não precisamos digitar random.choice, 
# podemos apenas digitar choice.

#from random import choice
#coin = choice(["cara", "coroa"]) # retorna aleatoriamente "cara"
#print(coin)

#podemos importar várias funções do módulo random, assim não precisamos digitar random.choice,
# nesse exemplo vamos importar choice e randint, que retorna um número inteiro aleatório entre dois números.

#import random
#number = random.randint(1, 10) # retorna um número inteiro aleatório entre 1 e 10
#print(number)

# exemplo shuffle, que embaralha uma lista de elementos. random.shuffle(lista)

import random
cards = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
random.shuffle(cards) # embaralha a lista de cartas
for card in cards:
    print(card) # imprime as cartas embaralhadas