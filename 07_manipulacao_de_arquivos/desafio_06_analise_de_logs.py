"""
DESAFIO 06: AUDITORIA E ANÁLISE DE LOGS SUSPEITOS
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Abra um arquivo de log, percorra suas linhas e contabilize quantas vezes
as palavras "ERROR" ou "FAIL" aparecem.
"""

# TODO: Desenvolva o script de auditoria abaixo:
with open("log.txt", "a", encoding= "utf-8") as arquivo:
    conteudo=arquivo.write("ERROR,FAIL,ERROR,FAIL,FAIL")

contador = 0
with open("log.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        contador += linha.count("ERROR")
        contador += linha.count("FAIL")

print("Total de ocorrências:", contador)