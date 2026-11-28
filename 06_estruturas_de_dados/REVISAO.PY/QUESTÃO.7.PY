print("\n--------Indice de Massa Corporal--------")
def calculo_de_massa_corporal(a,p):
    calculo=p/a**2
    return calculo

while True:
    Altura=float(input("Digite sua altura: "))
    Peso=float(input("Digite seu peso: "))
    Nome=(input("Digite seu nome: "))
    Peso_normal=0
    IMC=calculo_de_massa_corporal(Altura,Peso)
    if Nome.strip().upper()=="FIM":
            print("--------Encerrando Sistema--------")
            print(f"Essa é a quantidade de atletas em categoria (Normal)\n{Peso_normal}")
            break
    if IMC <18.5:
        print(f"Atleta {Nome} está abaixo do peso ")
    if IMC>=18.5 and IMC < 24.9:
        print(f"Atleta {Nome} está normal ")
        Peso_normal+=1    
    if IMC >25:
        print(f"Atleta {Nome} está em sobrepeso ")