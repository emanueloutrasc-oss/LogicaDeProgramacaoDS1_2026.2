matriz = [
    [10, 20],
    [30, 40]
]

soma = 0

for linha in matriz:
    for elemento in linha:
        soma += elemento

print("Matriz:", matriz)
print("Soma dos elementos:", soma)