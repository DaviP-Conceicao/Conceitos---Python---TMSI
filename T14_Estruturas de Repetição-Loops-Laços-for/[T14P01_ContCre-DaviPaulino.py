'''
NomeProg.. : T14P01_ContCreProg-DaviPaulino.py
Descrição.: 01) Contagem Crescente com valores de Início, Fim e Passo definidos
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''
import os          
import math       
os.system('cls')   

inicio = 1         
fim = 20           
passo = 2         

cont = 'S'        

while cont.upper() == 'S':        

    print("\nContagem Crescente Programador")
    print("--------------------------------")
    
    for c in range(inicio, fim + 1, passo):   
        print(c, end=' ')                    

    cont = input("\nContinua (S/N)? ")        

print("\nPrograma encerrado!")
input()
