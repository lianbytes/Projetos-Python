numero = int(input("Digite um número inteiro: "))
contador_digitos = 0
if numero == 0:
    contador_digitos = 1
else:
    temp = numero
    while temp != 0:
        temp = int(temp / 10)
        contador_digitos += 1
print(f"O número {numero} tem {contador_digitos} dígitos.")
