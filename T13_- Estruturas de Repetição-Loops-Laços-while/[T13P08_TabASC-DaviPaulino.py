'''
NomeProg.. : T13P08_TabASC-Davi.py
Descrição...: 08) Tabela ASCII.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math

cont = 'S'

while cont == 'S':
    print("\n=== T13P08 - Tabela ASCII ===\n")

    inicio = int(input("Código ASCII inicial: "))
    fim = int(input("Código ASCII final: "))

    i = inicio
    while i <= fim:
        print(f"{i} = {chr(i)}")
        i += 1

    print()
    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
