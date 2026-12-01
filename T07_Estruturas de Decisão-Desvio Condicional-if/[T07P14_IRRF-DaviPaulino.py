'''
NomeProg.. : T07P14_IRRF-DaviPaulino.py
Descrição...: 14) Calcular o IRRF (Imposto de Renda Retido na Fonte) com base na tabela da Receita Federal (sem usar else).
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

salario = float(input("Digite o salário bruto: "))

if salario <= 2259.20:
    imposto = 0
if salario > 2259.20 and salario <= 2826.65:
    imposto = salario * 0.075 - 169.44
if salario > 2826.65 and salario <= 3751.05:
    imposto = salario * 0.15 - 381.44
if salario > 3751.05 and salario <= 4664.68:
    imposto = salario * 0.225 - 662.77
if salario > 4664.68:
    imposto = salario * 0.275 - 896.00

print(f"IRRF a ser pago: R$ {imposto:.2f}")

input()
