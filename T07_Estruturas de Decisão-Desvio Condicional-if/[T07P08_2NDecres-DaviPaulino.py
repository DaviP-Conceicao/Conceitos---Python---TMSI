'''
NomeProg.. : T07P08_2NDecres-DaviPaulino.py
Descrição...: 08) Ordenar 2 números em ordem decrescente (sem usar else).
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))

if a < b:
    aux = a
    a = b
    b = aux

print("Ordem decrescente:", a, b)

input()
