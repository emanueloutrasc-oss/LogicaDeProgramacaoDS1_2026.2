print("--------Caixa-Eletrônico--------")
print("""
    1. Depositar
    2. Sacar
    3. Consultar
    4. Sair
    """)
saldo_atual = 0
while True:
    comando = int(input("Digite o comando aqui: "))
    if 1 < comando > 4:
        print("Comando inválido!")
        continue
    if comando == 4:
        print("--------Caixa-Encerrado--------")
        break
    elif comando == 1:
        digito = float(input("Digite o valor de depósito: "))
        if digito <= 0:
            print("Valor inválido!")
        else:
            saldo_atual += digito
            print("Depositado com sucesso!")
    elif comando == 2:
        valor_saque = float(input("Digite o valor de saque: "))
        if valor_saque <= 0:
            print("Valor inválido!")
        elif valor_saque > saldo_atual:
            print("Saldo insuficiente!")
        else:
            saldo_atual -= valor_saque
            print("Saque feito com sucesso!")
    elif comando == 3:
        print(f"Saldo atual: R$ {saldo_atual:.2f}")