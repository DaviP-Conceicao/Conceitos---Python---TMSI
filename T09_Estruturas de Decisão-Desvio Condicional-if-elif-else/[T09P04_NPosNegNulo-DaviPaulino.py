'''
NomeProg.. : T09P04_NPosNegNulo-DaviPaulino.py
Descrição...: 04) Verificar se um número é positivo, negativo ou nulo usando if/elif/else.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string


n = float(input("Digite um número: "))


if n > 0:
    print("O número é POSITIVO")
elif n < 0:
    print("O número é NEGATIVO")
else:
    print("O número é NULO")
    
    input()
