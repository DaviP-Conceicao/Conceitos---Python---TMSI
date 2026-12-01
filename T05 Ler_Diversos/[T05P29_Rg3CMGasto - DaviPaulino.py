'''
NomeProg.. : T05P29_Rg3CMGasto - DaviPaulinoConceição.py
Descrição..: 29) Cálculo do combustível gasto (litros)
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
distancia = float(input("Digite a distância percorrida (km): "))
consumo = float(input("Digite o consumo médio (km/l): "))

# P - Processamento
litros = distancia / consumo

# S - Saída
print(f"\nCombustível gasto = {litros:.2f} litros")

os.system("pause")

input()
