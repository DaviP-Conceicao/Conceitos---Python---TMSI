'''
NomeProg.. : T14P10_RelogioDigital-DaviPaulino.py
Descrição.: 10) Relógio Digital. [T14P10_RelogioDigital.py]
Autor......: Davi Paulino Conceição
Data........: 21/11/2025

'''

import os
import math
import time   
os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nRELÓGIO DIGITAL (CTRL + C para parar)")
    print("-------------------------------------")

    try:
        while True:     
            os.system('cls')
            hora = time.strftime("%H:%M:%S") 
            print("Hora atual:")
            print(hora)
            time.sleep(1)     
    except KeyboardInterrupt:
        print("\nRelógio parado pelo usuário.")

    cont = input("Deseja reiniciar (S/N)? ")

print("\nPrograma encerrado!")

input()
