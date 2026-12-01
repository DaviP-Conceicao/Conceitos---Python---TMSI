'''
NomeProg.. : T05P15_ConvCmPol - DaviPaulinoConceição.py
Descrição..: 15) Conversão de Centímetro para Polegada
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
cm = float(input("Digite o valor em centímetros: "))

# P - Processamento
polegadas = cm / 2.54

# S - Saída
print(f"\n{cm:.2f} cm equivalem a {polegadas:.2f} polegadas")

os.system("pause")

input()
