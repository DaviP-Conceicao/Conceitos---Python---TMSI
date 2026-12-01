'''
NomeProg.. : T13P10_RelogioDigital-Davi.py
Descrição...: 10) Relógio Digital.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math
import time

cont = 'S'

while cont == 'S':
    print("\n=== T13P10 - Relógio Digital ===\n")
    print("Pressione CTRL+C para parar.\n")

    try:
        while True:
            agora = time.localtime()
            h = agora.tm_hour
            m = agora.tm_min
            s = agora.tm_sec
            print(f"{h:02d}:{m:02d}:{s:02d}", end="\r")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nRelógio parado.\n")

    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
