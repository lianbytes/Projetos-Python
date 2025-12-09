print("=" * 25)
print("       CALCULADORA       ")
print("=" * 25)

while True:
    
    num1 = float(input("Digite um numero: "))
    num2 = float(input("Digite outro numero: "))

    print("=" * 25)
    
    print("(Caso queira sair, selecione Enter)")
    operacao = input("Escolha a operação (+, - * e /): ")

    print("=" * 25)

    if operacao == '+':
        print(num1 + num2)
        print("=" * 25)
    elif operacao == '-':
        print(num1 - num2)
        print("=" * 25)
    elif operacao == '*':
        print(num1 * num2)
        print("=" * 25)
    elif operacao == '/':
        print(num1 / num2)
        print("=" * 25)
    else:
        print("Operação invalida/Sair")
        break