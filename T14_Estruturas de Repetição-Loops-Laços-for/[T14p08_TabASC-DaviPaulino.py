'''
NomeProg.. : T14P08_TabASC-DaviPaulino.py
Descrição.: 08) Tabela ASCII (Somente em C, mas feito aqui em Python). [T14P08_TabASC.py]
Autor......: Davi Paulino Conceição
Author......: Davi Paulino Conceição
Data........: 21/11/2025

'''

import os
import math

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nTABELA ASCII (0 a 127)")


    for c in range(0, 128):      
        print(f"{c:3} = {chr(c)}")

    print("-----------------------------------")
    cont = input("Continua (S/N)? ")

print("\nPrograma encerrado!")
input()
