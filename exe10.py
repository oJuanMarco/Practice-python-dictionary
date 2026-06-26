vendas = { 
    "Eletrônicos": [ 
        {"produto": "Smartphone", "quantidade": 5, "valor_unitario": 2000}, 
        {"produto": "Tablet", "quantidade": 3, "valor_unitario": 1500}], 
    "Eletrodomésticos": [ 
        {"produto": "Geladeira", "quantidade": 2, "valor_unitario": 3000}, 
        {"produto": "Micro-ondas", "quantidade": 4, "valor_unitario": 800} ], 
    "Livros": [ 
        {"produto": "Livro A", "quantidade": 10, "valor_unitario": 50}, 
        {"produto": "Livro B", "quantidade": 5, "valor_unitario": 100}]}

for categoria in vendas:
    produto1 = float(vendas[categoria][0]["quantidade"] * vendas[categoria][0]["valor_unitario"])
    produto2 = float(vendas[categoria][1]["quantidade"] * vendas[categoria][1]["valor_unitario"])
    soma = produto1 + produto2
    print(f"-{categoria}: R$ {soma:.2f}")
