'''
NomeProg.. : T07P18_MReg3-DaviPaulino.py
Descrição...: 18) Regras de 3 e cálculos relacionados - sem while e sem else.
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

print("\n--- MENU PRINCIPAL: REGRAS DE 3 ---")
print("1 - Porcentagem")
print("2 - Velocidade Média")
print("3 - Consumo Médio")
print("4 - Circuito Elétrico (Lei de Ohm)")

op = int(input("Escolha uma opção (1 a 4): "))


if op == 1:
    print("\n--- PORCENTAGEM ---")
    print("1 - Quanto é X% de Y?")
    print("2 - X é que % de Y?")
    print("3 - Aumentar/Diminuir valor em X%")
    sub = int(input("Escolha uma sub-opção (1 a 3): "))

    if sub == 1:
        x = float(input("Percentual (%): "))
        y = float(input("Valor base: "))
        print("Resultado =", (x/100) * y)

    if sub == 2:
        x = float(input("Valor X: "))
        y = float(input("Valor Y: "))
        print("Percentual =", (x / y) * 100, "%")

    if sub == 3:
        v = float(input("Valor inicial: "))
        p = float(input("Percentual (%): "))
        print("1 - Aumento")
        print("2 - Desconto")
        tipo = int(input("Escolha: "))
        if tipo == 1:
            print("Novo valor =", v + (v * p / 100))
        if tipo == 2:
            print("Novo valor =", v - (v * p / 100))


if op == 2:
    print("\n--- VELOCIDADE MÉDIA ---")
    print("1 - Calcular velocidade média")
    print("2 - Calcular distância")
    print("3 - Calcular tempo")
    sub = int(input("Escolha uma sub-opção (1 a 3): "))

    if sub == 1:
        d = float(input("Distância (km): "))
        t = float(input("Tempo (h): "))
        print("Velocidade média =", d / t, "km/h")

    if sub == 2:
        v = float(input("Velocidade (km/h): "))
        t = float(input("Tempo (h): "))
        print("Distância =", v * t, "km")

    if sub == 3:
        d = float(input("Distância (km): "))
        v = float(input("Velocidade (km/h): "))
        print("Tempo =", d / v, "h")


if op == 3:
    print("\n--- CONSUMO MÉDIO ---")
    print("1 - Calcular consumo (km/l)")
    print("2 - Calcular distância")
    print("3 - Calcular litros gastos")
    sub = int(input("Escolha uma sub-opção (1 a 3): "))

    if sub == 1:
        d = float(input("Distância (km): "))
        l = float(input("Combustível (litros): "))
        print("Consumo médio =", d / l, "km/l")

    if sub == 2:
        c = float(input("Consumo médio (km/l): "))
        l = float(input("Litros: "))
        print("Distância =", c * l, "km")

    if sub == 3:
        d = float(input("Distância (km): "))
        c = float(input("Consumo médio (km/l): "))
        print("Litros gastos =", d / c, "l")

if op == 4:
    print("\n--- CIRCUITO ELÉTRICO (LEI DE OHM) ---")
    print("1 - Calcular Tensão (V = R × I)")
    print("2 - Calcular Corrente (I = V / R)")
    print("3 - Calcular Resistência (R = V / I)")
    sub = int(input("Escolha uma sub-opção (1 a 3): "))

    if sub == 1:
        r = float(input("Resistência (ohms): "))
        i = float(input("Corrente (amperes): "))
        print("Tensão =", r * i, "V")

    if sub == 2:
        v = float(input("Tensão (V): "))
        r = float(input("Resistência (ohms): "))
        print("Corrente =", v / r, "A")

    if sub == 3:
        v = float(input("Tensão (V): "))
        i = float(input("Corrente (A): "))
        print("Resistência =", v / i, "ohms")
        
        input()
