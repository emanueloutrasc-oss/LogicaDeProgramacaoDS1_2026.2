"""
EXERCÍCIO 01: Lista de Monitores
Disciplina: Lógica de Programação com Python

ENUNCIADO:
1. Crie uma lista com o primeiro monitor: "Ryan Mesquita Damasceno".
2. Adicione 2 novos monitores com .append().
3. Demonstre a mutabilidade alterando o nome na posição 0.
4. Imprima a lista final.
"""

# TODO: Desenvolva o algoritmo abaixo:
Ryan_Mesquita_Damasceno=[]
for i in range(1,3):
    i=(input(f"Digite o nome do {i}º monitor : "))
    Ryan_Mesquita_Damasceno.append(i)
    print("--------Monitor-adicionado----------")
n=Ryan_Mesquita_Damasceno
print(f"""
{Ryan_Mesquita_Damasceno}
\nAlterando a ordem:
{Ryan_Mesquita_Damasceno.sort()}
""")