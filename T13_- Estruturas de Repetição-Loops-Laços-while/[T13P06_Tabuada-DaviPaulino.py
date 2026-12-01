'''
NomeProg.. : T13P06_Tabuada-Davi.py
Descrição...: 06) Tabuada de um Número Qualquer.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math

cont = 'S'

while cont == 'S':
    print("\n=== T13P06 - Tabuada ===\n")

    n = int(input("Digite um número para ver sua tabuada: "))

    i = 1
    while i <= 10:
        print(f"{n} x {i} = {n*i}")
        i += 1

    print()
    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
