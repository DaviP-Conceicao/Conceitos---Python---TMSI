'''
NomeProg.. : T13P07_Soma1aN-Davi.py
Descrição...: 07) Soma dos números de 1 até N.
Author........: Davi Paulino Conceição
Data........: 14/11/2025

'''

import os
import math

cont = 'S'

while cont == 'S':
    print("\n=== T13P07 - Soma de 1 até N ===\n")

    n = int(input("Digite um número N: "))

    soma = 0
    i = 1
    while i <= n:
        soma += i
        i += 1

    print(f"\nSoma = {soma}\n")

    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
