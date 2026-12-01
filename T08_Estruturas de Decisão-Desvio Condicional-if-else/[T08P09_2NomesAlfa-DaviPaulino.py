'''
NomeProg.. : T08P09_2NomesAlfa-DaviPaulino.py
Descrição...: 09) Ordenar 2 nomes em ordem alfabética.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

n1 = input("Digite o primeiro nome: ")
n2 = input("Digite o segundo nome: ")

if n1.lower() > n2.lower():
    n1, n2 = n2, n1

print("Nomes em ordem alfabética:", n1, ",", n2)

input()
