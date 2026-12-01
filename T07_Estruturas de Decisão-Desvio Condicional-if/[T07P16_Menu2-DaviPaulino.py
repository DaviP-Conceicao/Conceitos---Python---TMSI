'''
NomeProg.. : T07P16_MFunMat-DaviPaulino.py
Descrição...: 16) Cálculos das Funções Matemáticas (20 opções) 
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

print("\n--- MENU DE FUNÇÕES MATEMÁTICAS ---")
print("1 - Seno")
print("2 - Cosseno")
print("3 - Tangente")
print("4 - Logaritmo Natural (ln)")
print("5 - Logaritmo Base 10")
print("6 - Exponencial (e^x)")
print("7 - Fatorial")
print("8 - Raiz Quadrada")
print("9 - Raiz Cúbica")
print("10 - Potência")
print("11 - Valor Absoluto")
print("12 - Grau → Radianos")
print("13 - Radianos → Graus")
print("14 - Parte Inteira")
print("15 - Máximo entre dois números")
print("16 - Mínimo entre dois números")
print("17 - Número arredondado")
print("18 - Número truncado")
print("19 - Hipotenusa (catetos)")
print("20 - Área do Círculo")

op = int(input("Escolha uma opção (1 a 20): "))

if op == 1:
    x = float(input("Ângulo (graus): "))
    print("Seno =", math.sin(math.radians(x)))

if op == 2:
    x = float(input("Ângulo (graus): "))
    print("Cosseno =", math.cos(math.radians(x)))

if op == 3:
    x = float(input("Ângulo (graus): "))
    print("Tangente =", math.tan(math.radians(x)))

if op == 4:
    x = float(input("Número: "))
    if x > 0:
        print("Logaritmo natural =", math.log(x))
    if x <= 0:
        print("Valor inválido para logaritmo natural.")

if op == 5:
    x = float(input("Número: "))
    if x > 0:
        print("Log base 10 =", math.log10(x))
    if x <= 0:
        print("Valor inválido para log base 10.")

if op == 6:
    x = float(input("Número: "))
    print("Exponencial =", math.exp(x))

if op == 7:
    n = int(input("Número inteiro: "))
    if n >= 0:
        print("Fatorial =", math.factorial(n))
    if n < 0:
        print("Não existe fatorial de número negativo.")

if op == 8:
    n = float(input("Número: "))
    if n >= 0:
        print("Raiz quadrada =", math.sqrt(n))
    if n < 0:
        print("Raiz complexa =", cmath.sqrt(n))

if op == 9:
    n = float(input("Número: "))
    print("Raiz cúbica =", n ** (1/3))

if op == 10:
    a = float(input("Base: "))
    b = float(input("Expoente: "))
    print("Potência =", math.pow(a, b))

if op == 11:
    n = float(input("Número: "))
    print("Valor absoluto =", abs(n))

if op == 12:
    g = float(input("Graus: "))
    print("Em radianos =", math.radians(g))

if op == 13:
    r = float(input("Radianos: "))
    print("Em graus =", math.degrees(r))

if op == 14:
    n = float(input("Número: "))
    print("Parte inteira =", math.trunc(n))

if op == 15:
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))
    print("Máximo =", max(a, b))

if op == 16:
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))
    
    input()
    
