'''
NomeProg.. : T14P06_Tabuada-DaviPaulino.py
Descrição.: 06) Tabuada de um Número Qualquer. [T14P06_Tabuada.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''

import os
import math

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nTABUADA")
    print("-------------------------")

    n = int(input("Digite um número: "))   

    print("-------------------------")

    for c in range(1, 11):
        print(f"{n} x {c:2} = {n*c}")

    cont = input("Continua (S/N)? ")

print("\nPrograma encerrado!")

input()
    