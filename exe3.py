lista_laura = set(input("Lista da Laura: ").lower().split())
lista_ana = set(input("Lista da Ana: ").lower().split())

print(f"\nItens em ambas as listas: {", ".join(lista_laura & lista_ana)}") 
print(f"\nItens exclusivos da Laura: {", ".join(lista_laura - lista_ana)}") 
print(f"\nItens exclusivos da Ana: {", ".join(lista_ana - lista_laura)}") 