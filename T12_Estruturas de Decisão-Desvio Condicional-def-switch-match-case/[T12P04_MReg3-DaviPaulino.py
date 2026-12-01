'''
NomeProg.. : T12P04_MReg3-Davi.py
Descrição...: 04) Regras de 3 (4 menus × 3 sub-opções cada)
Author........: Davi Paulino Conceição
Data..........: 14/11/2025

'''
def switch_porcentagem(op):
    match op:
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
            part= float(input("Parte: "))
            print("\nPERCENTUAL =", (part/tot)*100)
        case _:
            print("\nOPÇÃO INVÁLIDA!")


def switch_velocidade(op):
    match op:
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
            print("\nOPÇÃO INVÁLIDA!")

def switch_consumo(op):
    match op:
        case 1:
            km = float(input("Km percorridos: "))
            l  = float(input("Litros gastos: "))
            print("\nKm/L =", km/l)
        case 2:
            km = float(input("Km percorridos: "))
            c  = float(input("Consumo (km/l): "))
            print("\nLitros gastos =", km/c)
        case 3:
            l  = float(input("Litros: "))
            c  = float(input("Consumo (km/l): "))
            print("\nKm percorridos =", l*c)
        case _:
            print("\nOPÇÃO INVÁLIDA!")


def switch_circuito(op):
    match op:
        case 1:
            r = float(input("Resistência (R): "))
            i = float(input("Corrente (I): "))
            print("\nTensão (U) =", r*i)
        case 2:
            u = float(input("Tensão (U): "))
            r = float(input("Resistência (R): "))
            print("\nCorrente (I) =", u/r)
        case 3:
            u = float(input("Tensão (U): "))
            i = float(input("Corrente (I): "))
            print("\nResistência (R) =", u/i)
        case _:
            print("\nOPÇÃO INVÁLIDA!")


print("\nMENU – REGRAS DE 3")
print("1) Porcentagem")
print("2) Velocidade Média")
print("3) Consumo Médio")
print("4) Circuito Simples")

menu = int(input("\nEscolha o menu: "))

if menu == 1:
    print("\nSUBMENU – PORCENTAGEM")
    print("1) Calcular porcentagem")
    print("2) Achar percentual")
    print("3) Percentual da parte no todo")
    op = int(input("\nEscolha: "))
    switch_porcentagem(op)

elif menu == 2:
    print("\nSUBMENU – VELOCIDADE MÉDIA")
    print("1) Velocidade média")
    print("2) Distância")
    print("3) Tempo")
    op = int(input("\nEscolha: "))
    switch_velocidade(op)

elif menu == 3:
    print("\nSUBMENU – CONSUMO")
    print("1) Km/L")
    print("2) Litros gastos")
    print("3) Distância percorrida")
    op = int(input("\nEscolha: "))
    switch_consumo(op)

elif menu == 4:
    print("\nSUBMENU – CIRCUITO")
    print("1) Tensão (U)")
    print("2) Corrente (I)")
    print("3) Resistência (R)")
    op = int(input("\nEscolha: "))
    switch_circuito(op)

else:
    print("\nOPÇÃO INVÁLIDA NO MENU PRINCIPAL!")
    
    input()
