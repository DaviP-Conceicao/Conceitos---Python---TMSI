'''
NomeProg.. : T05P48_InverteTextoVar - DaviPaulinoConceição.py
Descrição..: 48) Guardar em outra variável a palavra invertida (5 caracteres)
Author......: Davi Paulino Conceição
Data........: 26/09/2025

'''

import os, math, cmath, string

# E - Entrada
palavra = input("Digite uma palavra com 5 caracteres: ")

# P - Processamento
invertida = palavra[::-1]

# S - Saída
print(f"\nNova variável com a palavra invertida: {invertida}")

os.system("pause")

input()
