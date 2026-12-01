'''
NomeProg..: T04P02_CodASCIICar-DaviPaulinoConceição.py
Descrição.: 02) Digitar um código ASCII e escrever o caractere correspondente
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025

'''

import os
import string

# Entrada (usuário digita um número que representa um código ASCII)
codigo = int(input("Digite um código ASCII (0-255): "))

# Processamento (a função chr transforma o código em caractere)
caractere = chr(codigo)

# Saída
print("\nResultado = ", caractere)

os.system("pause")

input()
