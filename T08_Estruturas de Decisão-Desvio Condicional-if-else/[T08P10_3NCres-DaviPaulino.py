'''
NomeProg.. : T08P10_3NCres-DaviPaulino.py
Descrição...: 10) Ordenar 3 números em ordem crescente usando apenas if e else.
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

if a <= b and a <= c:
    if b <= c:
        print("Ordem crescente:", a, b, c)
    else:
        print("Ordem crescente:", a, c, b)
elif b <= a and b <= c:
    if a <= c:
        print("Ordem crescente:", b, a, c)
    else:
        print("Ordem crescente:", b, c, a)
else:
    if a <= b:
        print("Ordem crescente:", c, a, b)
    else:
        print("Ordem crescente:", c, b, a)
        
        input()
