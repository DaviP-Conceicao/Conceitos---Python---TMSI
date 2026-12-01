'''
NomeProg.. : T08P08_2NDecres-DaviPaulino.py
Descrição...: 08) Ordenar 2 números em ordem decrescente.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

if a < b:
    a, b = b, a

print("Números em ordem decrescente:", a, b)

input()
