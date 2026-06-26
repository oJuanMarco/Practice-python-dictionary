participantes = { 
    "Mariana": 25, 
    "Carlos": 32, 
    "Beatriz": 28, 
    "Rafael": 35 }

print(f"Nomes dos participantes: {", ".join(list(participantes.keys()))}") 
print(f"Idades dos participantes: {", ".join(list(str(value) for value in participantes.values()))}\n") 

for chave,valor in participantes.items():
    print(f"-{chave}: {valor} anos")