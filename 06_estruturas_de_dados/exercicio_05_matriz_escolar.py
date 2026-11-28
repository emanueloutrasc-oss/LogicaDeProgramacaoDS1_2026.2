"""
EXERCÍCIO 05: Matriz Bidimensional Escolar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma matriz com 3 alunos [nome, nota1, nota2].
Percorra a matriz, calcule a média de cada um e exiba:
"Aluno: [Nome] | Média: [Média] | Situação: [Aprovado / Prova Final]"
(Critério: Média >= 6.0 aprovado).
"""

# TODO: Desenvolva o algoritmo abaixo:

alunos = []

for i in range(3):
    print(f"\n--- Cadastro do {i + 1}º Aluno ---")
    nome = input("Nome do aluno: ")
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    alunos.append([nome, nota1, nota2])

print("\n--- RESULTADOS ---")

for nome, nota1, nota2 in alunos:
    media = (nota1 + nota2) / 2
    situacao = "Aprovado" if media >= 6.0 else "Prova Final"
    
    print(f"Aluno: {nome} | Média: {media:.1f} | Situação: {situacao}")
