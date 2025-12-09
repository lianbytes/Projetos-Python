from random import randint

numero_secreto = randint(0, 100)
tentativas = 0

while True:
    tentativa_str = input("Adivinhe o número (1-10) ou digite 0 para sair: ")
    tentativa = int(tentativa_str)

    if tentativa == 0:
        print("Você desistiu. O jogo acabou.")
        break

    tentativas += 1

    if tentativa == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas!")
        break
    elif tentativa < numero_secreto:
        print("Muito baixo! Tente um número maior.")
    else:
        print("Muito alto! Tente um número menor.")
