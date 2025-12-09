indice = int(input("Digite o índice (1 a 26): "))

def indice_do_alfabeto(indice):
    alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if 1 <= indice <= 26:
        return alfabeto[indice - 1]
    else:
        return ''

print(indice_do_alfabeto(indice))
