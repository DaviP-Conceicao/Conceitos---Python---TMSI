'''
NomeProg..: T04P07_MaiMinASCII-DaviPaulinoConceição.py
Descrição.: 07) Transformar caractere maiúsculo em minúsculo sem usar lower()
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025

'''

import os
import string

# Entrada
caractere = input("Digite um caractere MAIÚSCULO: ")

# Processamento
# ord() pega o código ASCII
# Para transformar em minúsculo, somamos +32
codigo = ord(caractere)
codigo_minusculo = codigo + 32
resultado = chr(codigo_minusculo)

# Saída
print("\nResultado = ", resultado)

os.system("pause")

input()
