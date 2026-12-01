'''
NomeProg.. : T07P07_2NCres-DaviPaulino.py
Descrição...: 07) Ordenar 2 números em ordem crescente (sem usar else).
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))

if a > b:
    aux = a
    a = b
    b = aux

print("Ordem crescente:", a, b)

input()
