palavra = input("Digite uma palavra: ")

contador = 0

vogais = "aeiouAEIOU"

for letra in palavra:
    if letra in vogais:
        contador += 1
print(f"A palavra {palavra}, tem {contador} vogais.")