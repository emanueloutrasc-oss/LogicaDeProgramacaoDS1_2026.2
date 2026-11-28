def calcular_juros(v,t,nm):
    juros_finais=v*(1+nm/100)**t
    return juros_finais

juros=float(input("Digite o valor da taxa a ser aplicada(%):"))
valor_inicial=int(input("Digite o valor inicial a ser calculado: "))
tempo=int(input("Digite o tempo de aplicação (em meses): "))
calculo=calcular_juros(valor_inicial,tempo,juros)
meta=float(input("Caso tenha alguma meta digite aqui: "))

plano_mensal=0
for n in range(1,tempo+1):
    plano_mensal+=calculo/tempo
    print(f"Mês {n} de {tempo}: {plano_mensal:.2f}")
    if plano_mensal>meta:
        print("META ATINGIDA!!")
print("\n----AO TOTAL----")
print(f"esse é o valor total investido: {calculo:.2f}")
print(f"esse é o Total ganho em juros mensal: {calculo-valor_inicial:.2f}")

