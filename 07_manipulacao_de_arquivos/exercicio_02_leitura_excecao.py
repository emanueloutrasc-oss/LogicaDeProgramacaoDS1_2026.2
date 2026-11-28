"""
EXERCÍCIO 02: Leitura com Tratamento de Exceção
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Tente ler o arquivo `dados_iniciais_casas_paulino.csv`.
Trate a exceção FileNotFoundError com try-except exibindo alerta amigável.
"""

# TODO: Desenvolva o algoritmo abaixo:
try:
    with open("dados_iniciais_casas_paulino.csv", "w") as arquivos:
        arquivos.write
except:
    print("Ocorreu um erro,vacilei kkkk")