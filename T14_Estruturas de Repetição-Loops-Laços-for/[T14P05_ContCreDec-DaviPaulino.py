'''
NomeProg.. : T14P05_ContCreDecUsu-DaviPaulino.py
Descrição.: 05) Contagem Cres. / Dec. com valores de Início, Fim e Passo digitados pelo USUÁRIO. [T14P05_ContCreDecUsu.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025

'''

import os
import math

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nContagem Crescente / Decrescente (Usuário)")
 


    inicio = int(input("Digite o valor de início: "))
    fim = int(input("Digite o valor de fim....: "))
    passo = int(input("Digite o valor do passo.: "))


    if inicio < fim:
        
        for c in range(inicio, fim + 1, abs(passo)):
            print(c, end=' ')
    else:
    
        for c in range(inicio, fim - 1, -abs(passo)):
            print(c, end=' ')

    cont = input("\nContinua (S/N)? ")

print("\nPrograma encerrado!")
