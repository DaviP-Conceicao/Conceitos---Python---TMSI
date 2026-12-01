'''
NomeProg.. : T05P17_ConvCelsiusFahr - DaviPaulinoConceição.py
Descrição..: 17) Conversão de Celsius para Fahrenheit
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
celsius = float(input("Digite a temperatura em °C: "))

# P - Processamento
fahrenheit = (celsius * 9/5) + 32

# S - Saída
print(f"\n{celsius:.2f} °C equivalem a {fahrenheit:.2f} °F")

os.system("pause")

input()
