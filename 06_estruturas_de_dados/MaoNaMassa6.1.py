carrinho_compras = []

for i in range(3):
    produto = input(f"Digite o {i + 1}º produto: ")
    carrinho_compras.append(produto)

carrinho_compras.sort()

print("\nCarrinho de compras em ordem alfabética:")
print(carrinho_compras)