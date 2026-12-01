'''
NomeProg.. : T08P19_MReg3-DaviPaulino.py
Descrição...: 19) Menu para cálculos das Regras de 3 (12 opções em 4 submenus), sem while.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

print("==== MENU PRINCIPAL - REGRAS DE 3 ====")
print("1 - Porcentagem")
print("2 - Velocidade Média")
print("3 - Consumo Médio")
print("4 - Circuito Elétrico Simples")
print("=======================================")

op = int(input("Escolha uma opção: "))


if op == 1:
    print("\n--- PORCENTAGEM ---")
    print("1 - Calcular X% de Y")
    print("2 - Calcular quanto % X é de Y")
    print("3 - Achar valor total a partir do percentual")
    sub = int(input("Escolha: "))

    if sub == 1:
        x = float(input("Porcentagem: "))
        y = float(input("Valor base: "))
        print(f"{x}% de {y} = {(x / 100) * y}")
    elif sub == 2:
        x = float(input("Parte: "))
        y = float(input("Total: "))
        print(f"{x} é {(x / y) * 100:.2f}% de {y}")
    elif sub == 3:
        parte = float(input("Parte: "))
        perc = float(input("Porcentagem: "))
        print(f"Valor total = {parte / (perc / 100)}")
    else:
        print("Subopção inválida!")

elif op == 2:
    print("\n--- VELOCIDADE MÉDIA ---")
    print("1 - Calcular Velocidade Média")
    print("2 - Calcular Distância")
    print("3 - Calcular Tempo")
    sub = int(input("Escolha: "))

    if sub == 1:
        d = float(input("Distância (km): "))
        t = float(input("Tempo (h): "))
        print("Velocidade média:", d / t, "km/h")
    elif sub == 2:
        v = float(input("Velocidade (km/h): "))
        t = float(input("Tempo (h): "))
        print("Distância:", v * t, "km")
    elif sub == 3:
        d = float(input("Distância (km): "))
        v = float(input("Velocidade (km/h): "))
        print("Tempo:", d / v, "h")
    else:
        print("Subopção inválida!")


elif op == 3:
    print("\n--- CONSUMO MÉDIO ---")
    print("1 - Calcular consumo (km/l)")
    print("2 - Calcular distância percorrida")
    print("3 - Calcular litros gastos")
    sub = int(input("Escolha: "))

    if sub == 1:
        d = float(input("Distância (km): "))
        l = float(input("Litros consumidos: "))
        print("Consumo médio:", d / l, "km/l")
    elif sub == 2:
        c = float(input("Consumo (km/l): "))
        l = float(input("Litros: "))
        print("Distância percorrida:", c * l, "km")
    elif sub == 3:
        d = float(input("Distância (km): "))
        c = float(input("Consumo (km/l): "))
        print("Litros gastos:", d / c)
    else:
        print("Subopção inválida!")
        
elif op == 4:
    print("\n--- CIRCUITO ELÉTRICO SIMPLES ---")
    print("1 - Calcular Tensão (V = R * I)")
    print("2 - Calcular Corrente (I = V / R)")
    print("3 - Calcular Resistência (R = V / I)")
    sub = int(input("Escolha: "))

    if sub == 1:
        r = float(input("Resistência (ohms): "))
        i = float(input("Corrente (amperes): "))
        print("Tensão (V):", r * i)
    elif sub == 2:
        v = float(input("Tensão (V): "))
        r = float(input("Resistência (ohms): "))
        print("Corrente (I):", v / r)
    elif sub == 3:
        v = float(input("Tensão (V): "))
        i = float(input("Corrente (A): "))
        print("Resistência (R):", v / i)
    else:
        print("Subopção inválida!")

else:
    print("Opção inválida!")
    
    input()
