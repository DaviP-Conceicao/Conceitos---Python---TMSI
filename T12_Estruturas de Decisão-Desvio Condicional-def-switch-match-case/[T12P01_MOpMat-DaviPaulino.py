'''
NomeProg.. : T12P01_MOpMat-Davi.py
Descrição...: 01) Operações Matemáticas (7 opções)
Author........: Davi Paulino Conceição
Data..........: 14/11/2025

'''

import math
import os

def switch(opc, n1, n2):
    match opc:
        case 1:
            print("\nSOMA =", n1 + n2)
        case 2:
            print("\nSUBTRAÇÃO =", n1 - n2)
        case 3:
            print("\nMULTIPLICAÇÃO =", n1 * n2)
        case 4:
            print("\nDIVISÃO =", n1 / n2)
        case 5:
            print("\nRESTO =", n1 % n2)
        case 6:
            print("\nPOTÊNCIA =", n1 ** n2)
        case 7:
            print("\nMÉDIA =", (n1 + n2) / 2)
        case _:
            print("\n\nOPÇÃO INVÁLIDA!!!")
            print("DIGITE UM NÚMERO ENTRE 1 E 7!")

print("\nMENU - OPERAÇÕES MATEMÁTICAS")
print("1) Soma")
print("2) Subtração")
print("3) Multiplicação")
print("4) Divisão")
print("5) Resto")
print("6) Potência")
print("7) Média")

opc = int(input("\nEscolha a opção: "))
n1  = float(input("Digite o 1º número: "))
n2  = float(input("Digite o 2º número: "))

switch(opc, n1, n2)

input()
