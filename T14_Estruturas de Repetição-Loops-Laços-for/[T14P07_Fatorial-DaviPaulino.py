'''
NomeProg.. : T14P07_Fatorial-DaviPaulino.py
Descrição.: 07) Fatorial de um Número Qualquer. [T14P07_Fatorial.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''

import os
import math

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nFATORIAL")

    n = int(input("Digite um número: "))

    fat = 1   

    for c in range(1, n+1):
        fat *= c

    print("-------------------------")
    print(f"{n}! = {fat}")
    print("-------------------------")

    cont = input("Continua (S/N)? ")

print("\nPrograma encerrado!")

input()
