'''
NomeProg.. : T05P06_PerimetroQuadrilatero - DaviPaulinoConceição.py
Descrição..: 06) Cálculo do perímetro de um quadrilátero
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
lado1 = float(input("Digite o lado 1: "))
lado2 = float(input("Digite o lado 2: "))
lado3 = float(input("Digite o lado 3: "))
lado4 = float(input("Digite o lado 4: "))

# P - Processamento
perimetro = lado1 + lado2 + lado3 + lado4

# S - Saída
print(f"\nPerímetro do quadrilátero = {perimetro:.2f}")

os.system("pause")

input()
