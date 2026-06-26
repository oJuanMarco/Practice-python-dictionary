produtos = []

for i in range(3):
    nome=input("\nInforme o nome do produto: ").lower().title()
    quantidade = int(input("Informe a quantidade: "))

    produto = (nome,quantidade)
    produtos.append(produto)

dicionario = dict(produtos)
print(f"Dicionário de produtos: {dicionario}")