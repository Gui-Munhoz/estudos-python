# comandos para mostrar list

# listar os estudantes de Hogwarts, usando uma lista para armazenar os nomes dos estudantes.
#students = ["Harry", "Ron", "Hermione", "Draco"]

# quando usar print, se colocar em [] o numero equivalente ao índice do elemento que você quer acessar na lista. 
# Por exemplo, students[0] acessa o primeiro elemento da lista, que é "Harry".

# forma lenta
#print(students[0]) # Output: Harry  
#print(students[1]) # Output: Ron    
#print(students[2]) # Output: Hermione

#forma eficiente (use nomes de variáveis que façam sentido com o que você está fazendo)
#for student in students:
#    print(student) # Output: Harry, Ron, Hermione

#outra forma de resolver com numeros usando len() para pegar o tamanho da lista e range() 
# para criar uma sequência de números que vai de 0 até o tamanho da lista - 1.
#for i in range(len(students)):
#    print(i +1,students[i]) # Output: Harry, Ron, Hermione

# listar de que cada casa é cada aluno, usando associação de listas, usando o mesmo índice para acessar os elementos correspondentes em cada lista.
#houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]

#usar {} é uma forma de usar associação dentro da váriável como um dicionário, onde cada elemento é uma chave e um valor.

# usando enter na virgula para separar os elementos e ficar mais legível, mas não é obrigatório.
#students = {
#    "Harry": "Gryffindor", 
#    "Ron": "Gryffindor", 
#    "Hermione": "Gryffindor", 
#    "Draco": "Slytherin"
#    }

# para printar o dicionário inteiro, basta usar print() com o nome da variável. Se colocar Harry, por exemplo, vai dar erro, porque não existe uma variável chamada Harry, mas sim uma chave dentro do dicionário.
#print(students ["Harry"]) # Output: Gryffindor
#print(students ["Ron"]) # Output: Gryffindor
#print(students ["Hermione"]) # Output: Gryffindor
#print(students ["Draco"]) # Output: Slytherin   

#for student in students:
#    print(student, "is in", students[student]) # Output: Harry is in Gryffindor, Ron is in Gryffindor, Hermione is in Gryffindor, Draco is in Slytherin

# vamos criar um dicionário com o estudate, sua casa e patrono, usando uma lista de dicionários, onde cada dicionário representa um estudante e suas informações.
students = [
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell Terrier"},
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    #None representa a ausência de valor, ou seja, o patrono do Draco não foi definido.
    {"name": "Draco", "house": "Slytherin", "patronus": None}
]

for student in students:
    print(student ["name"], student ["house"], student ["patronus"])