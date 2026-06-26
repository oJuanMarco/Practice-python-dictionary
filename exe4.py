lista1 = set(p.strip() for p in input("Permissões principais: ").lower().split(", "))
lista2 = set(p.strip() for p in input("Permissões solicitadas: ").lower().split(", "))

if lista2.issubset(lista1):
    print("As permissões solicitadas fazem parte das permissões principais.")
else:
    print("As permissões solicitadas não fazem parte das permissões principais.")