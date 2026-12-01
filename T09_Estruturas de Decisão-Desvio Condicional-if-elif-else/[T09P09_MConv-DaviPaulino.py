'''
NomeProg.. : T09P09_MConv-DaviPaulino.py
Descrição...: 09) Menu de conversões (8 opções) usando if/elif/else.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

print("==== MENU DE CONVERSÕES ====")
print("1 - Celsius → Fahrenheit")
print("2 - Fahrenheit → Celsius")
print("3 - Metros → Centímetros")
print("4 - Centímetros → Metros")
print("5 - Quilômetros → Milhas")
print("6 - Milhas → Quilômetros")
print("7 - Horas → Minutos")
print("8 - Minutos → Horas")
print("=====================================")

op = int(input("Escolha uma opção (1-8): "))

if op == 1:
    c = float(input("Temperatura em °C: "))
    print("Em Fahrenheit:", (c * 9/5) + 32)
elif op == 2:
    f = float(input("Temperatura em °F: "))
    print("Em Celsius:", (f - 32) * 5/9)
elif op == 3:
    m = float(input("Metros: "))
    print("Em centímetros:", m * 100)
elif op == 4:
    cm = float(input("Centímetros: "))
    print("Em metros:", cm / 100)
elif op == 5:
    km = float(input("Quilômetros: "))
    print("Em milhas:", km * 0.621371)
elif op == 6:
    mi = float(input("Milhas: "))
    print("Em quilômetros:", mi / 0.621371)
elif op == 7:
    h = float(input("Horas: "))
    print("Em minutos:", h * 60)
elif op == 8:
    m = float(input("Minutos: "))
    print("Em horas:", m / 60)
else:
    print("Opção inválida!")
    
    input()
