'''
NomeProg.. : T13P14_MenuTextoCalc-Davi.py
Descrição...: 14) Menu com as 13 opções anteriores.
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math
import time

cont = 'S'

while cont == 'S':
    print("\n=== T13P14 - MENU COMPLETO ===\n")
    print("1 - Contagem Crescente (Prog)")
    print("2 - Contagem Decrescente (Prog)")
    print("3 - Contagem Crescente (Usu)")
    print("4 - Contagem Decrescente (Usu)")
    print("5 - Contagem Cres/Dec (Usu)")
    print("6 - Tabuada")
    print("7 - Fatorial")
    print("8 - ASCII")
    print("9 - Cronômetro")
    print("10 - Relógio Digital")
    print("11 - Fibonacci")
    print("12 - Rolagem Palavra")
    print("13 - Somatória / Média")
    print("0 - Sair")

    opc = input("\nEscolha: ")

    if opc == "0":
        break
    else:
        print("\nFunção correspondente estaria aqui (exercícios anteriores).\n")
        time.sleep(1)

    cont = input("Voltar ao menu (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
