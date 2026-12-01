'''
NomeProg.. : T05P20_ConvKelvinCelsius - DaviPaulinoConceição.py
Descrição..: 20) Conversão de Kelvin para Celsius
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
kelvin = float(input("Digite a temperatura em K: "))

# P - Processamento
celsius = kelvin - 273.15

# S - Saída
print(f"\n{kelvin:.2f} K equivalem a {celsius:.2f} °C")

os.system("pause")

input()
