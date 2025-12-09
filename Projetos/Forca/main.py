import os, random

frutas = ['banana', 'laranja', 'abacaxi', 'uva', 'caju']

animais = ['cachorro', 'gato', 'coelho', 'calopsita', 'galinha']

nomes = ['maria', 'ana', 'gabriel', 'joaquim', 'rafael']

opcao = 0

palavra = 0

os.system('cls')

print('='*30)
print('-- J O G O  D A  F O R C A --')
print('='*30)

print('\nEscolha um tema: ')
print('[ 1 ] - FRUTAS')
print('[ 2 ] - ANIMAIS')
print('[ 3 ] - NOMES')
print('[ 4 ] - SAIR')

opcao = int(input('Opção: '))

if opcao == 1:
    palavra = random.choice(frutas)

elif opcao == 2:
    palavra = random.choice(animais)

elif opcao == 3:
    palavra = random.choice(nomes)

else:
    print('\nSaindo...')
    exit()

print(f"\nA palavra tem {len(palavra)} letras!\n")

for letra in palavra:
    tentativa = input('Tente uma letra: ').lower()

    while tentativa != letra:
        print('Errou! Tente novamente.')
        tentativa = input('Tente uma letra: ').lower()
        
    print('Acertou!')