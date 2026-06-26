participantes = { 
    "Workshop 1": {"Alice", "Bruno", "Carla", "Diego"}, 
    "Workshop 2": {"Fernanda", "Gustavo", "Helena"} } 

deletar = input("Nome do participante a ser removido: ").title()
if deletar in participantes["Workshop 1"]:
    participantes["Workshop 1"].discard(deletar)
    print("Participante removido! ")
    print(participantes["Workshop 1"])

elif deletar in participantes["Workshop 2"]:
    participantes["Workshop 2"].discard(deletar)
    print("Participante removido! ")
    print( participantes["Workshop 2"])
    
else:
    print("Participante não encontrado")