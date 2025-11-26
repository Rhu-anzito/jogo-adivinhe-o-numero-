#importar a função radint() do modulo random
from random import randint

#gerar um numero inteiro aleatorio de 1 a 100 e atribui a variavel
numero_secreto = randint (1, 100)

while True:

    try:
        palpite = int(input("adivinhe o numero secreto (1-100): "))

        if(palpite<1 or palpite>100):
            print("digite um inteiro entre 1 e 100")
        elif numero_secreto == palpite:
            print(f"Parabens, voce acertou!. O numeor secreto é {palpite}")
            break
        elif numero_secreto < palpite:
            print(f"O numero secreto é menor do que {palpite}")
        else:
            print(f"O numero secreto é maior do que {palpite}")

    except ValueError:
        print("Erro! Digite um inteiro entre 1 e 100")