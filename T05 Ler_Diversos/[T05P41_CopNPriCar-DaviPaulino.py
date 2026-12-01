'''
NomeProg.. : T05P41_CopNPriCar - DaviPaulinoConceição.py
Descrição..: 41) Mostrar os N primeiros caracteres de uma palavra
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
palavra = input("Digite uma palavra: ")
n = int(input("Digite a quantidade de caracteres que deseja copiar: "))

# P - Processamento
n_primeiros = palavra[:n]

# S - Saída
print(f"\nOs {n} primeiros caracteres: {n_primeiros}")

os.system("pause")

input()
