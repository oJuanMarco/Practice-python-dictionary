estoque = { 
    "caderno universitário": 50, 
    "caneta azul": 120, 
    "borracha branca": 30 }

produto_atualizado = input("Nome do produto a ser atualizado: ").lower()
quantidade_atualizada = int(input("Nova quantidade: "))

if produto_atualizado in estoque:
    estoque[produto_atualizado]=quantidade_atualizada
    print("\nQuantidade atualizada com sucesso!") 
    print(estoque)
else:
    print("\nProduto não encontrado")