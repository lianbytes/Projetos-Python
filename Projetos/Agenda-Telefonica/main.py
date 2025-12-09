agenda = {}

while True:
    nome = input("Nome (ou 'sair'): ")
    if nome == "sair":
        break
    telefone = input("Telefone: ")
    agenda[nome] = telefone

print("\nContatos salvos: ")
for nome, telefone in agenda.items():
    print(nome, "-", telefone)