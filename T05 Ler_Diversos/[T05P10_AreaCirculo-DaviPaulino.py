'''
NomeProg.. : T05P10_AreaCirculo - DaviPaulinoConceição.py
Descrição..: 10) Área de um Círculo
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
raio = float(input("Digite o raio do círculo: "))

# P - Processamento
area = math.pi * raio**2

# S - Saída
print(f"\nÁrea do círculo = {area:.2f}")

os.system("pause")

input()
