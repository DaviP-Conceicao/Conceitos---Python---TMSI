'''
NomeProg..: T04P03_CarCodASCII-DaviPaulinoConceição.py
Descrição.: 03) Digitar um caractere e escrever o código ASCII correspondente
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025

'''

import os
import string

# Entrada (usuário digita apenas um caractere)
caractere = input("Digite um caractere: ")

# Processamento (a função ord retorna o código ASCII do caractere)
codigo = ord(caractere)

# Saída
print("\nResultado = ", codigo)

os.system("pause")

input()
