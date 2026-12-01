'''
NomeProg.. : T14P13_SomQuaMed-DaviPaulino.py
Descrição.: 13) Somatória, Quantidade e Média de Números digitados até 0.    [T14P13_SomQuaMed.py]
Author......: Davi Paulino Conceição
Data........: 21/11/2025
'''

import os
import math

os.system('cls')

cont = 'S'

while cont.upper() == 'S':
    print("\nSOMA – QUANTIDADE – MÉDIA")
    print("------------------------------------")

    soma = 0      
    qtd = 0         

    while True:
        n = float(input("Digite um número (0 para parar): "))

        if n == 0:   
            break

        soma += n
        qtd += 1

    print("------------------------------------")

    if qtd == 0:
        print("Nenhum número digitado!")
    else:
        media = soma / qtd
        print(f"Soma......: {soma}")
        print(f"Quantidade: {qtd}")
        print(f"Média.....: {media}")

    print("------------------------------------")
    cont = input("Continua (S/N)? ")

print("\nPrograma encerrado!")
input()
