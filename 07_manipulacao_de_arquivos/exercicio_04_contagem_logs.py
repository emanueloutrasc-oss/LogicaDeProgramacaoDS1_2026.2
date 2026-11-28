"""
EXERCÍCIO 04: Contagem de Falhas em Logs
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia um arquivo de texto e conte a frequência de palavras-chave de erro
exibindo o relatório consolidado.
"""

# TODO: Desenvolva o algoritmo abaixo:
from collections import Counter

palavras_chave = ["error", "critical", "fatal", "warning", "exception", "fail"]
try:
    with open("sistema.log", "r", encoding="utf-8") as arquivo:
        palavras = arquivo.read().lower().split()
        contagem = Counter(palavras)
    print("=== RELATÓRIO DE ERROS ===")
    total = 0
    for palavra in palavras_chave:
        qtd = contagem[palavra]
        total += qtd
        print(palavra.upper(), "->", qtd, "ocorrências")
    print("-" * 27)
    print("TOTAL        |", total, "ocorrências")

except FileNotFoundError:
    print("Arquivo não encontrado.")