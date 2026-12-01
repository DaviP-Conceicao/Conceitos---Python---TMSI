'''
NomeProg.. : T08P12_3NomesAlfa-DaviPaulino.py
Descrição...: 12) Ordenar 3 nomes em ordem alfabética usando apenas if e else.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

n1 = input("Digite o 1º nome: ")
n2 = input("Digite o 2º nome: ")
n3 = input("Digite o 3º nome: ")

n1_lower = n1.lower()
n2_lower = n2.lower()
n3_lower = n3.lower()

if n1_lower <= n2_lower and n1_lower <= n3_lower:
    if n2_lower <= n3_lower:
        print("Ordem alfabética:", n1, ",", n2, ",", n3)
    else:
        print("Ordem alfabética:", n1, ",", n3, ",", n2)
elif n2_lower <= n1_lower and n2_lower <= n3_lower:
    if n1_lower <= n3_lower:
        print("Ordem alfabética:", n2, ",", n1, ",", n3)
    else:
        print("Ordem alfabética:", n2, ",", n3, ",", n1)
else:
    if n1_lower <= n2_lower:
        print("Ordem alfabética:", n3, ",", n1, ",", n2)
    else:
        print("Ordem alfabética:", n3, ",", n2, ",", n1)
        
        input()
