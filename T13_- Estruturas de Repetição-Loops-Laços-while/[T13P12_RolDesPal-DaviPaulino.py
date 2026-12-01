'''
NomeProg.. : T13P12_RolDesPal-Davi.py
Descrição...: 12) Rolagem de palavra em loop infinito.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math
import time

cont = 'S'

while cont == 'S':
    print("\n=== T13P12 - Rolagem de Palavra ===\n")

    palavra = input("Digite uma palavra: ")

    try:
        while True:
            for letra in palavra:
                print(letra * 5)
                time.sleep(0.2)
                os.system('cls' if os.name == 'nt' else 'clear')
    except KeyboardInterrupt:
        print("\nRolagem encerrada.\n")

    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
