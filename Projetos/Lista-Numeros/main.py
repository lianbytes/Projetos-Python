lista = []
count = 0

quantidade = int(input("Digite a quantidade de numero que deseja digitar: "))

while quantidade != count:
    numero = lista.append(float(input("Digit um numero: ")))
    count += 1

print("Lista: ", lista, "\nMaior: ", max(lista), "\nMenor: ", min(lista))
print("Soma: ", max(lista) + min(lista))