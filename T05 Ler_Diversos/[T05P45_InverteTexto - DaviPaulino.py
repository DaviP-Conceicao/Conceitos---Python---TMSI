'''
NomeProg.. : T05P45_InverteTexto - DaviPaulinoConceição.py
Descrição..: 45) Mostrar uma palavra de 5 caracteres em ordem inversa (mesma linha)
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
palavra = input("Digite uma palavra com 5 caracteres: ")

# P - Processamento
invertida = palavra[::-1]

# S - Saída
print(f"\nPalavra invertida: {invertida}")

os.system("pause")

input()
