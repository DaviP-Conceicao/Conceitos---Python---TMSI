'''
NomeProg.. : T08P13_NPosNegNulo-DaviPaulino.py
Descrição...: 13) Verificar se um número é Negativo, Positivo ou Nulo.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

num = float(input("Digite um número: "))

if num > 0:
    print("Número POSITIVO.")
elif num < 0:
    print("Número NEGATIVO.")
else:
    print("Número NULO (zero).")

input()