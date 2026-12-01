'''
NomeProg.. : T05P31_Rg3CSCorrente - DaviPaulinoConceição.py
Descrição..: 31) Cálculo da Corrente elétrica (Lei de Ohm)
Author......: Davi Paulino Conceição
'''

import os, math, cmath, string

# E - Entrada
tensao = float(input("Digite a tensão elétrica (V): "))
resistencia = float(input("Digite a resistência elétrica (Ω): "))

# P - Processamento
corrente = tensao / resistencia

# S - Saída
print(f"\nCorrente elétrica = {corrente:.2f} A")

os.system("pause")

input()
