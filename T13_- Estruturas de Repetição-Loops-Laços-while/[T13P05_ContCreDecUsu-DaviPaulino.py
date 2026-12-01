'''
NomeProg.. : T13P05_ContCreDecUsu-Davi.py
Descrição...: 05) Contagem Crescente ou Decrescente conforme valores do usuário.
Author........: Davi Paulino Conceição
Data........: 14/11/2025

'''

import os
import math

cont = 'S'

while cont == 'S':
    print("\n=== T13P05 - Contagem Crescente ou Decrescente ===\n")

    inicio = int(input("Digite o valor inicial: "))
    fim = int(input("Digite o valor final: "))
    passo = int(input("Digite o passo (>0): "))
    if passo <= 0:
        passo = 1

    if inicio < fim:
        C = inicio
        while C <= fim:
            print(C, end=' ')
            C += passo
    else:
        C = inicio
        while C >= fim:
            print(C, end=' ')
            C -= passo

    print("\n")
    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S', 'N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
