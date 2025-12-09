from random import randint

opcoes = ["Pedra", "Papel", "Tesoura"]

print("As opções são:")
print("Pedra - 0")
print("Papel - 1")
print("Tesoura - 2")

contador_comp = 0
contador_jog = 0

while True:

    computador = randint(0, 2)
    jogador = int(input("Qual a sua Jogada? "))

    print("O computador escolheu:", opcoes[computador])

    if computador == jogador:
        print("Empate!")
    elif (computador == 0 and jogador == 2) or (computador == 1 and jogador == 0) or (computador == 2 and jogador == 1):
        print("Computador venceu!")
        contador_comp +=1
    else:
        print("Você venceu!")
        contador_jog +=1
    
    if contador_comp >= 3:
        print("\nO computador venceu a partida!")
        break 
    elif contador_jog >= 3:
        print("\nVocê venceu a partida!")
        break