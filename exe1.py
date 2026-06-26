lista = set()

while True:
    convidado = input("Digite o nome do convidado: \n").lower().title()
    if convidado != "Sair":
        lista.add(convidado)
    else:
        break

print(f"Convidados confirmados: {", ".join(lista)}")