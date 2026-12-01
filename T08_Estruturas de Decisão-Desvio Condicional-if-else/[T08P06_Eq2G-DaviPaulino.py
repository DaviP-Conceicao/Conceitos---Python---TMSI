'''
NomeProg.. : T08P06_Eq2G-DaviPaulino.py
Descrição...: 06) Resolver a equação do 2º grau e mostrar mensagem se o delta for negativo.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

delta = b**2 - 4*a*c

if delta < 0:
    print("Delta negativo! Não existem raízes reais.")
else:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    print("As raízes são:", x1, "e", x2)
    
    input()
