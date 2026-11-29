#vamos criar uma representação de um obstaculo como no jogo super mario bros

#Obstaculo Vertical
#for _ in range(3):
#    print("#")

#def main():
#    print_collumn(3)

#def print_collumn(height):
#    print("#\n" * height, end='')

#main()

#Obstaculo Horizontal
#def main():
#    print_row(4)

#def print_row(width):
#    print("?" * width)

#main()

#obstaculo Horizontal e Vertical
def main():
    print_square(3)

def print_square(size):

    # para cada linha do quadrado, vamos imprimir uma linha de # com o tamanho do quadrado
    for i in range(size):
        # para cada coluna do quadrado, vamos imprimir um # sem pular linha
        for j in range(size):
            #printa o # sem pular linha
            print("#", end="")

        print()

main()