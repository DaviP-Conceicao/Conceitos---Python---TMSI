'''
NomeProg.. : T09P06_IRRF-DaviPaulino.py
Descrição...: 06) Calcular IRRF mensal usando if/elif/else.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string


salario = float(input("Digite o salário mensal: "))

if salario <= 1903.98:
    irrf = 0
elif salario <= 2826.65:
    irrf = salario * 0.075
elif salario <= 3751.05:
    irrf = salario * 0.15
elif salario <= 4664.68:
    irrf = salario * 0.225
else:
    irrf = salario * 0.275

print("IRRF a ser pago: R$", round(irrf,2))

input()
