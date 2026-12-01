'''
NomeProg.. : T05P30_Rg3CSTensao - DaviPaulinoConceição.py
Descrição..: 30) Cálculo da Tensão elétrica (Lei de Ohm)
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
corrente = float(input("Digite a corrente elétrica (A): "))
resistencia = float(input("Digite a resistência elétrica (Ω): "))

# P - Processamento
tensao = corrente * resistencia

# S - Saída
print(f"\nTensão elétrica = {tensao:.2f} V")

os.system("pause")

input()
