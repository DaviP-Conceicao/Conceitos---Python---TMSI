'''
NomeProg.. : T14P11_Fibonacci-DaviPaulino.py
Descrição.: 11) Os N primeiros elementos da Série de Fibonacci. [T14P11_Fibonacci.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''

import os
import math

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nSÉRIE DE FIBONACCI")
    print("---------------------------")

    n = int(input("Quantos termos deseja? "))

    t1, t2 = 0, 1   

    print("---------------------------")
    print("Série:")

    for c in range(n):
        print(t1, end=' ')
        t3 = t1 + t2
        t1 = t2
        t2 = t3

    print("\n---------------------------")
    cont = input("Continua (S/N)? ")

print("\nPrograma encerrado!")
