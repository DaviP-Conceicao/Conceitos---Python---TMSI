'''
NomeProg.. : T05P21_Regra3Simples - DaviPaulinoConceição.py
Descrição..: 21) Regra de 3 simples (proporção direta)
Author......: Davi Paulino Conceição
Data........: 26/09/2025

'''

import os, math, cmath, string

# E - Entrada
a = float(input("Digite o valor de A: "))
b = float(input("Digite o valor de B: "))
c = float(input("Digite o valor de C: "))

# P - Processamento
d = (b * c) / a

# S - Saída
print(f"\nResultado da regra de 3 simples: {d:.2f}")

os.system("pause")

input()
