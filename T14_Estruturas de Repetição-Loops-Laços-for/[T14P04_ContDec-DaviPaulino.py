'''
NomeProg.. : T14P04_ContDecUsu-DaviPaulino.py
Descrição.: 04) Contagem Decrescente com valores de Início, Fim e Passo digitados  pelo USUÁRIO. [T14P04_ContDecUsu.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''

import os
import math

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nContagem Decrescente Usuário")
    print("-----------------------------")

    inicio = int(input("Digite o valor de início: "))
    fim = int(input("Digite o valor de fim....: "))
    passo = int(input("Digite o valor do passo.: "))

    for c in range(inicio, fim - 1, -abs(passo)):
        print(c, end=' ')

  
    cont = input("\nContinua (S/N)? ")

print("\nPrograma encerrado!")
input()
