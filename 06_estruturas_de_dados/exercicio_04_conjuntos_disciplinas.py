"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:

aluno_web=set()
aluno_banco=set()

while True:
  web=int(input("Digite quantidade de alunos web:  "))
  banco=int(input("Digite a quantidade de alunos bancos: "))
  if web==0 or banco ==0:
    print(f"essa é a quantidade de alunos em web e banco: {aluno_web & aluno_banco}")
    print(f"essa é a diferença entre as quantidades de alunos_web e aluno_banco: {aluno_web - aluno_banco}")
    break
  aluno_web.add(web)
  aluno_banco.add(banco)