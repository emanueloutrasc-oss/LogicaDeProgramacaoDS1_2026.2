
"""
EXERCÍCIO 01: Gerenciador de Contexto e Log de Rede
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Use `with open("acessos_laboratorio.txt", "w")` para criar e salvar
os horários de entrada e saída de 3 turmas no laboratório.
"""

# TODO: Desenvolva o algoritmo abaixo:
nome_aluno = input("Digite seu nome: ")
ano = input("Digite o ano/turma: ")
entrada = input("Horário de entrada (ex: 14:00): ")
saida = input("Horário de saída (ex: 16:30): ")

with open("acessos_laboratorio.txt", "a", encoding="utf-8") as arquivo:
    linha = f"Aluno: {nome_aluno} | Turma: {ano} | Entrada: {entrada} | Saída: {saida}\n"
    arquivo.write(linha)

with open("acessos_laboratorio.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
