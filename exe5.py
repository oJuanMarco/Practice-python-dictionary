lista1 = set(input("Tarefas equipe_a: ").lower().split(", "))
lista2 = set(input("Tarefas equipe_b: ").lower().split(", "))
tarefas = lista1 | lista2
print(f"\nTarefas gerais: {", ".join(tarefas)}")

tarefas.discard(input("\nQual tarefa deseja remover?: ").lower())
print(f"Tarefas Finais: {", ".join(tarefas)}")