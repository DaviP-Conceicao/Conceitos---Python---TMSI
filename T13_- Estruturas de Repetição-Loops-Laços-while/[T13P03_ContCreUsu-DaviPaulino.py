'''
NomeProg.. : T13P02_ContDecProg-Davi.py
Descrição...: 02) Contagem Decrescente com valores de Início, Fim e Passo definidos pelo PROGRAMADOR.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math

inicio = 20   
fim    = 2   
passo  = 3   

cont = 'S'

while cont == 'S':
 
    print("\n=== T13P02 - Contagem Decrescente (PROGRAMADOR) ===\n")
    print("Início:", inicio)
    print("Fim:   ", fim)
    print("Passo: ", passo)
    print("\nResultado da contagem:")

    
    C = inicio                   
  
    while C >= fim:
        print(C, end=' ')
        C -= passo               

    print("\n")                 


    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S', 'N'):
        cont = input("Entrada inválida. Digite S ou N: ").strip().upper()

print("\nPrograma finalizado. Obrigado!\n")

input()
