def tarifa_diaturna(D):
    frete = 4.00 + D * 2.50
    return frete

def tarifa_noturna(N):
    frete = 6.00 + N * 3.20
    return frete

print("\n---- Sistema de Tarifa ----")
while True:
    classificacao = input(
        "Digite se a corrida foi:\n"
        "De dia (D)\n"
        "De noite (N)\n"
        "Para encerrar (E): "
    ).strip().upper()
    if classificacao == "E":
        print("-------- Sistema Encerrado --------")
        break
    if classificacao not in ("D", "N"):
        print("Comando inválido. Digite (D) para dia, (N) para noite ou (E) para encerrar.")
        continue
    distancia = float(input("Digite a distância: "))
    if distancia < 0:
        print("-------- Sistema Encerrado --------")
        break
    if classificacao == "D":
        tarifa = tarifa_diaturna(distancia)
    else:
        tarifa = tarifa_noturna(distancia)
    print(f"Esse é o frete a pagar: R$ {tarifa:.2f}\n")