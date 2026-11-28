"""
EXERCÍCIO 03: Adição ao Final de Arquivo (Append)
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Abra o arquivo `despesas_viagem.txt` no modo 'a' e anexe uma nova linha
de despesa sem apagar o histórico anterior.
"""

# TODO: Desenvolva o algoritmo abaixo:

with open("despesas_viagem.txt", "a", encoding= "utf-8") as arquivo:
    linha=("Despesas a mais: (água,comida,aluguel)\n")
    arquivo=arquivo.write(linha)
