'''
NomeProg.. : T13P04_ContDecUsu-Davi.py
Descrição...: 04) Contagem Decrescente com valores digitados pelo USUÁRIO.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math

cont = 'S'

while cont == 'S':
    print("\n=== T13P04 - Contagem Decrescente (USUÁRIO) ===\n")

    inicio = int(input("Digite o valor inicial (inteiro): "))
    fim = int(input("Digite o valor final (inteiro): "))
    passo = int(input("Digite o passo (inteiro e > 0): "))
    if passo <= 0:
        passo = 1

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