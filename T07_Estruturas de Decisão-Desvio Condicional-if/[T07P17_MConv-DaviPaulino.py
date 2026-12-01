'''
NomeProg.. : T07P17_MConv-DaviPaulino.py
Descrição...: 17) Cálculos das Conversões (08 opções)
Autor........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

print("\n--- MENU DE CONVERSÕES ---")
print("1 - Celsius → Fahrenheit")
print("2 - Fahrenheit → Celsius")
print("3 - Metros → Centímetros")
print("4 - Centímetros → Metros")
print("5 - Quilômetros → Metros")
print("6 - Metros → Quilômetros")
print("7 - Horas → Minutos")
print("8 - Minutos → Horas")

op = int(input("Escolha uma opção (1 a 8): "))

if op == 1:
    c = float(input("Celsius: "))
    print("Fahrenheit =", (c * 9/5) + 32)

if op == 2:
    f = float(input("Fahrenheit: "))
    print("Celsius =", (f - 32) * 5/9)

if op == 3:
    m = float(input("Metros: "))
    print("Centímetros =", m * 100)

if op == 4:
    c = float(input("Centímetros: "))
    print("Metros =", c / 100)

if op == 5:
    km = float(input("Quilômetros: "))
    print("Metros =", km * 1000)

if op == 6:
    m = float(input("Metros: "))
    print("Quilômetros =", m / 1000)

if op == 7:
    h = float(input("Horas: "))
    print("Minutos =", h * 60)

if op == 8:
    m = float(input("Minutos: "))
    print("Horas =", m / 60)
    
    input()
