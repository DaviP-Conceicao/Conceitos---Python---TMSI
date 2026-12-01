'''
NomeProg.. : T05P24_DescontoPercentual - DaviPaulinoConceição.py
Descrição..: 24) Cálculo de desconto percentual
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
valor = float(input("Digite o valor inicial: "))
percentual = float(input("Digite o percentual de desconto (%): "))

# P - Processamento
desconto = valor * (percentual / 100)
novo_valor = valor - desconto

# S - Saída
print(f"\nValor inicial: {valor:.2f}")
print(f"Desconto: {desconto:.2f}")
print(f"Valor com desconto: {novo_valor:.2f}")

os.system("pause")

input()
