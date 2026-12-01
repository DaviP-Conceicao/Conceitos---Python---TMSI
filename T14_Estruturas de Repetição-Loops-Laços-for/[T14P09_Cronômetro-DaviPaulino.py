'''
NomeProg.. : T14P09_Cronometro-DaviPaulino.py
Descrição.: 09) Cronômetro Digital. [T14P09_Cronômetro.py]
Autohor......: Davi Paulino Conceição
Data........: 21/11/2025

'''

import os
import math
import time   # Necessário para contagem de tempo

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nCRONÔMETRO DIGITAL")
    print("------------------------------")

    limite = int(input("Contar até quantos segundos? "))

    print("------------------------------")

    # Loop de contagem
    for s in range(0, limite + 1):
        os.system('cls')
        print(f"Contagem: {s} s")
        time.sleep(1)    # Espera 1 segundo

    print("------------------------------")
    cont = input("Continua (S/N)? ")

print("\nPrograma encerrado!")
