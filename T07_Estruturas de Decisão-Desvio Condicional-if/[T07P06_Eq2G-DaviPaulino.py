'''
NomeProg.. : T07P06_Eq2G-DaviPaulino.py
Descrição...: 06) Calcular a equação do 2º grau e exibir mensagem se o Delta for negativo.
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

delta = b**2 - 4*a*c

if delta >= 0:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    print("Delta positivo ou zero. Raízes reais:")
    print("x1 =", x1, "x2 =", x2)

if delta < 0:
    x1 = (-b + cmath.sqrt(delta)) / (2*a)
    x2 = (-b - cmath.sqrt(delta)) / (2*a)
    print("Delta negativo. Raízes complexas:")
    print("x1 =", x1, "x2 =", x2)
    
    input()
