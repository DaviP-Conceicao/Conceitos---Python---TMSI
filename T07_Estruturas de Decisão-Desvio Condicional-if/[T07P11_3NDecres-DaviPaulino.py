'''
NomeProg.. : T07P11_3NDecres-DaviPaulino.py
Descrição...: 11) Ordenar 3 números em ordem decrescente (sem usar else).
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))
c = float(input("Terceiro número: "))

if a < b:
    aux = a
    a = b
    b = aux

if a < c:
    aux = a
    a = c
    c = aux

if b < c:
    aux = b
    b = c
    c = aux

print("Ordem decrescente:", a, b, c)

input()
