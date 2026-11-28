"""
EXERCÍCIO 05: Consolidador de Notas em Arquivo
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia a nota final de 5 alunos, armazene em uma lista e, ao final,
salve cada nota em uma nova linha do arquivo `notas_finais_2026.txt`.
"""

# TODO: Desenvolva o algoritmo abaixo:

notas = []
print("Digite a nota final de 5 alunos:")
for i in range(5):
    nota = float(input(f"Aluno {i + 1}: "))
    notas.append(nota)

with open("notas_finais_2026.txt", "w", encoding="utf-8") as arquivo:
    for nota in notas:
        arquivo.write(str(nota) + "\n")

print("\nNotas salvas com sucesso no arquivo 'notas_finais_2026.txt'!")