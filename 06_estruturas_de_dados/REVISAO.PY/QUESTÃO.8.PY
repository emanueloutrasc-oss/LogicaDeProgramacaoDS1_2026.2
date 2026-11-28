print("\n------ Caixa de Supermercado ------")

print("""Produtos do Mercado
1. Óleo: R$ 3,50
2. Arroz: R$ 2,00
3. Feijão: R$ 3,00
4. Macarrão: R$ 3,50
0. Finalizar compra
""")

def calculo(x, y):
    valor = x * y
    return valor

Oleo = 0
Arroz = 0
Feijao = 0
Macarrao = 0
while True:
    itens = int(input("Digite o código do produto: "))
    if itens == 0:
        print("\n--------- Caixa Encerrado ---------")
        break
    if itens < 1 or itens > 4:
        print("Produto inválido!")
        continue
    quantidade = int(input("Digite a quantidade desejada: "))
    if quantidade <= 0:
        print("Quantidade inválida!")
        continue
    if itens == 1:
        Oleo += calculo(3.50, quantidade)
    elif itens == 2:
        Arroz += calculo(2.00, quantidade)
    elif itens == 3:
        Feijao += calculo(3.00, quantidade)
    elif itens == 4:
        Macarrao += calculo(3.50, quantidade)

valor_total = Oleo + Arroz + Feijao + Macarrao
if valor_total > 200:
    valor_desconto = valor_total * 0.90
    print(f"""
Valor original: R$ {valor_total:.2f}
Desconto de 10%: R$ {valor_total * 0.10:.2f}
Valor a pagar: R$ {valor_desconto:.2f}
""")
else:
    print(f"Valor a pagar: R$ {valor_total:.2f}")