'''
NomeProg.. : T14P02_ContDecProg-DaviPaulino.py
Descrição.: 02) Contagem Decrescente com valores de Início, Fim e Passo definidos   pelo PROGRAMADOR. [T14P02_ContDecProg.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''

import os     
import math    

os.system('cls')  

inicio = 20    
fim = 0         
passo = -2      

cont = 'S'     

while cont.upper() == 'S':       
    print("\nContagem Decrescente Programador")

    for c in range(inicio, fim - 1, passo):   
        print(c, end=' ')

    print("\n---------------------------------")
    cont = input("\nContinua (S/N)? ")        

print("\nPrograma encerrado!")

input()
