"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:

entrada_usuario = input("Digite os itens separados por vírgula: ")
itens = [item.strip() for item in entrada_usuario.split(",")]
itens_unicos = set(itens)
print("\nItens únicos informados:", itens_unicos)

estoque = {
    "maçã": 10,
    "banana": 5,
    "laranja": 8,
    "uva": 12
}

consulta = input("\nQual item você deseja consultar no estoque? ").strip()
quantidade = estoque.get(consulta, "Item não cadastrado no estoque")
print(f"Resultado para '{consulta}': {quantidade}")