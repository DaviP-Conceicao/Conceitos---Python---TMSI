'''
NomeProg.. : T13P13_SomQuaMed-Davi.py
Descrição...: 13) Somatória, quantidade e média até digitar 0.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math

cont = 'S'

while cont == 'S':
    print("\n=== T13P13 - Somatória / Quantidade / Média ===\n")

    soma = 0
    qtd = 0

    n = float(input("Digite um número (0 para parar): "))

    while n != 0:
        soma += n
        qtd += 1
        n = float(input("Digite um número (0 para parar): "))

    if qtd > 0:
        media = soma / qtd
    else:
        media = 0

    print(f"\nSomatória = {soma}")
    print(f"Quantidade = {qtd}")
    print(f"Média = {media}\n")

    cont = input("Continua (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")
input()
