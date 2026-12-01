'''
NomeProg..: T04P06_MinMaiASCII-DaviPaulinoConceição.py
Descrição.: 06) Transformar caractere minúsculo em maiúsculo sem usar upper()
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025

'''

import os
import string

# Entrada
caractere = input("Digite um caractere minúsculo: ")

# Processamento
# ord() pega o código ASCII do caractere
# Letras minúsculas estão 32 posições à frente das maiúsculas
codigo = ord(caractere)
codigo_maiusculo = codigo - 32
resultado = chr(codigo_maiusculo)  # chr transforma o código de volta em caractere

# Saída
print("\nResultado = ", resultado)

os.system("pause")

input()
