'''
NomeProg.. : T13P09_Cronometro-Davi.py
Descrição...: 09) Cronômetro Digital.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math
import time

cont = 'S'

while cont == 'S':
    print("\n=== T13P09 - Cronômetro Digital ===\n")

    s = int(input("Quantos segundos deseja contar? "))

    i = 0
    while i <= s:
        print(f"{i} seg")
        time.sleep(1)
        i += 1

    print("\nFim do cronômetro.\n")

    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
