'''
NomeProg.. : T11P04_MReg3-Davi.py
Descrição...: 04) Regras de 3 (Porcentagem, Velocidade, Consumo, Circuito)
Author........: Davi Paulino Conceição
Data..........: 14/11/2025

'''
def switch_porcentagem(opc):
    match opc:
        case 1:
            v = float(input("Valor: "))
            p = float(input("Percentual (%): "))
            print("\nRESULTADO =", (v*p)/100)
        case 2:
            v = float(input("Valor original: "))
            a = float(input("Valor acrescido: "))
            print("\nPERCENTUAL =", (a/v)*100)
        case 3:
            tot = float(input("Total: "))
            part = float(input("Parte: "))
            print("\nPERCENTUAL =", (part/tot)*100)
        case _:
            print("\nOpção inválida!")

def switch_velocidade(opc):
    match opc:
        case 1:
            d = float(input("Distância (km): "))
            t = float(input("Tempo (h): "))
            print("\nVelocidade média =", d/t)
        case 2:
            v = float(input("Velocidade: "))
            t = float(input("Tempo: "))
            print("\nDistância =", v*t)
        case 3:
            d = float(input("Distância: "))
            v = float(input("Velocidade: "))
            print("\nTempo =", d/v)
        case _:
            print("\nOpção inválida!")

def switch_consumo(opc):
    match opc:
        case 1:
            km = float(input("Km percorridos: "))
            l  = float(input("Litros gastos: "))
            print("\nKm/L =", km/l)
        case 2:
            km = float(input("Km percorridos: "))
            c  = float(input("Consumo km/l: "))
            print("\nLitros gastos =", km/c)
        case 3:
            l  = float(input("Litros: "))
            c  = float(input("Consumo km/l: "))
            print("\nKm percorridos =", l*c)
        case _:
            print("\nOpção inválida!")

def switch_circuito(opc):
    match opc:
        case 1:
            r = float(input("Resistência: "))
            i = float(input("Corrente: "))
            print("\nTensão (V) =", r*i)
        case 2:
            u = float(input("Tensão: "))
            r = float(input("Resistência: "))
            print("\nCorrente (I) =", u/r)
        case 3:
            u = float(input("Tensão: "))
            i = float(input("Corrente: "))
            print("\nResistência (R) =", u/i)
        case _:
            print("\nOpção inválida!")

print("\nMENU – REGRAS DE 3")
print("1) Porcentagem")
print("2) Velocidade Média")
print("3) Consumo Médio")
print("4) Circuito Simples")

menu = int(input("\nEscolha o menu: "))

if menu == 1:
    print("\nSUBMENU – PORCENTAGEM")
    print("1) Calcular porcentagem")
    print("2) Achar percentual entre dois valores")
    print("3) Percentual de uma parte no total")
    op = int(input("\nEscolha: "))
    switch_porcentagem(op)

elif menu == 2:
    print("\nSUBMENU – VELOCIDADE")
    print("1) Velocidade média (km/h)")
    print("2) Distância")
    print("3) Tempo")
    op = int(input("\nEscolha: "))
    switch_velocidade(op)

elif menu == 3:
    print("\nSUBMENU – CONSUMO")
    print("1) Km/l")
    print("2) Litros gastos")
    print("3) Distância percorrida")
    op = int(input("\nEscolha: "))
    switch_consumo(op)

elif menu == 4:
    print("\nSUBMENU – CIRCUITO")
    print("1) Tensão")
    print("2) Corrente")
    print("3) Resistência")
    op = int(input("\nEscolha: "))
    switch_circuito(op)

else:
    print("\nOpção inválida!")
    
    input()
