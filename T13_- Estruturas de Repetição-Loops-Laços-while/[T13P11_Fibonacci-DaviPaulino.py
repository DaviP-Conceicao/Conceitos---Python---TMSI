'''
NomeProg.. : T13P11_Fibonacci-Davi.py
Descrição...: 11) Série de Fibonacci.
Author........: Davi Paulino Conceição
Data........: 14/11/2025

'''

import os
import math

cont = 'S'

while cont == 'S':
    print("\n=== T13P11 - Fibonacci ===\n")

    n = int(input("Quantos termos deseja? "))

    a = 0
    b = 1
    i = 1

    while i <= n:
        print(a, end=" ")
        c = a + b
        a = b
        b = c
        i += 1

    print("\n")
    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
