nota1 = int(input("Digite a primeira nota: "))
nota2 = int(input("Digite a segunda nota: "))
nota3 = int(input("digite a terceira nota: "))

soma = nota1 + nota2 + nota3
media = soma/3

if media > 6:
    print("O aluno esta acima da média")
elif media == 6:
    print("O aluno esta na média")
else:
    print("O aluno esta abaixo da média")
