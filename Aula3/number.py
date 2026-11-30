# use o try para validar a entrada do usuário

# aqui ele tenta converter a entrada do usuário para um inteiro. Se o usuário digitar algo que não pode ser convertido para inteiro, 
# ele vai gerar uma exceção ValueError e o programa vai imprimir uma mensagem de erro.
#try:
#    x = int(input("Qual é o x?"))
#    print(f"x é {x}")
#except ValueError:
#    print("x não é um inteiro válido.")

# se eu colocar o print fora do try, ele vai dar um erro que o x não está definido, para consertar
# isso precisa do else para executar depois do except.
#try:
#    x = int(input("Qual é o x?")
#except ValueError:
#    print("x não é um inteiro válido.")
#else:
#    print(f"x é {x}")

# usando um loop

while True: 
    try:
        x = int(input("Qual é o x?"))
    except ValueError:
        print("x não é um inteiro válido.")
    else:
        break
print(f"x é {x}")
