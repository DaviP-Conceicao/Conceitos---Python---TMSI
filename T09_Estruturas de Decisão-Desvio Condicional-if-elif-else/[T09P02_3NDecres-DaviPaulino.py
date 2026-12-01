'''
NomeProg.. : T09P02_3NDecres-DaviPaulino.py
Descrição...: 02) Ordenar 3 números em ordem decrescente usando if/elif/else.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

a = float(input("Digite o 1º número: "))
b = float(input("Digite o 2º número: "))
c = float(input("Digite o 3º número: "))


if a >= b and a >= c:
    if b >= c:
        print("Ordem decrescente:", a, b, c)
    else:
        print("Ordem decrescente:", a, c, b)
elif b >= a and b >= c:
    if a >= c:
        print("Ordem decrescente:", b, a, c)
    else:
        print("Ordem decrescente:", b, c, a)
else:
    if a >= b:
        print("Ordem decrescente:", c, a, b)
    else:
        print("Ordem decrescente:", c, b, a)
        
        input()
