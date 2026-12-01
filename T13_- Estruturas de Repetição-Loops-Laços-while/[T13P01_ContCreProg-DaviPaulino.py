'''
NomeProg.. : T13P01_ContCreProg-Davi.py
Descrição.: 01) Contagem Crescente com valores de Início, Fim e Passo definidos pelo PROGRAMADOR.
Author......: Davi Paulino Conceição
Data........: 14/11/2025
'''
import os   
import math 

inicio = 1   
fim = 20    
passo = 2    

cont = 'S'   

while cont == 'S':  

    print("\nContagem Crescente (PROGRAMADOR)\n")
    print(f"Início = {inicio}")
    print(f"Fim    = {fim}")
    print(f"Passo  = {passo}\n")
    print("Resultado da contagem:\n")

    C = inicio 

    while C <= fim:  
        print(C, end=' ')  
        C += passo       

    print("\n")

    cont = input("Continua (S/N)? ").upper()

    while cont not in ('S', 'N'):
        cont = input("Digite apenas S ou N: ").upper()
        
        input()



