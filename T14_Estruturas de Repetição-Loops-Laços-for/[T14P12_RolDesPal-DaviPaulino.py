'''
NomeProg.. : T14P12_RolDesPal-DaviPaulino.py
Descrição.: 12) Rolagem (loop infinito) dos desenhos das letras formando uma palavra.  [T14P12_RolDesPal.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''

import os
import math
import time

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nROLAGEM DE PALAVRA")
    print("-------------------------------------")

    palavra = input("Digite a palavra para rolar: ")

    print("Pressione CTRL + C para parar.")
    time.sleep(2)

    try:
        while True:
            os.system('cls')
            print(palavra)
            palavra = palavra[1:] + palavra[0]   # Move primeira letra para o fim
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\nRolagem parada pelo usuário.")

    cont = input("\nDeseja reiniciar (S/N)? ")

print("\nPrograma encerrado!")

input()
