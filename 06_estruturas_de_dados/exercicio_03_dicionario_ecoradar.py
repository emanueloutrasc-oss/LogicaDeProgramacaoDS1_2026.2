"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:
funcionarios = {
    "101": "Gerente de Projetos",
    "102": "Desenvolvedor Python",
    "103": "Analista de Suporte"
}

matricula = input("Digite a matrícula para consultar o cargo: ")
if matricula in funcionarios:
    print(f"Cargo correspondente: {funcionarios[matricula]}")
else:
    print("Matrícula não encontrada.")