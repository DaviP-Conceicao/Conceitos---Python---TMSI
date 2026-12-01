'''
NomeProg.. : T08P15_IRRF-DaviPaulino.py
Descrição...: 15) Calcular o IRRF com base na tabela da Receita Federal.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

salario = float(input("Digite o salário bruto: "))

if salario <= 2259.20:
    irrf = 0
elif salario <= 2826.65:
    irrf = (salario * 0.075) - 169.44
elif salario <= 3751.05:
    irrf = (salario * 0.15) - 381.44
elif salario <= 4664.68:
    irrf = (salario * 0.225) - 662.77
else:
    irrf = (salario * 0.275) - 896.00

print(f"IRRF calculado: R$ {irrf:.2f}")

input()
