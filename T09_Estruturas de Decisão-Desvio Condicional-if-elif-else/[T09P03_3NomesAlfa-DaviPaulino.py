'''
NomeProg.. : T09P03_3NomesAlfa-DaviPaulino.py
Descrição...: 03) Ordenar 3 nomes em ordem alfabética usando if/elif/else.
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


n1l = n1.lower()
n2l = n2.lower()
n3l = n3.lower()

if n1l <= n2l and n1l <= n3l:
    if n2l <= n3l:
        print("Ordem alfabética:", n1, ",", n2, ",", n3)
    else:
        print("Ordem alfabética:", n1, ",", n3, ",", n2)
elif n2l <= n1l and n2l <= n3l:
    if n1l <= n3l:
        print("Ordem alfabética:", n2, ",", n1, ",", n3)
    else:
        print("Ordem alfabética:", n2, ",", n3, ",", n1)
else:
    if n1l <= n2l:
        print("Ordem alfabética:", n3, ",", n1, ",", n2)
    else:
        print("Ordem alfabética:", n3, ",", n2, ",", n1)
        
        input()
