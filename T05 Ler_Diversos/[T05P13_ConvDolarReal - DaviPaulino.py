'''
NomeProg.. : T05P13_ConvDolarReal - DaviPaulinoConceição.py
Descrição..: 13) Conversão de Dólar para Real
Author......: Davi Paulino Conceição
Data........: 26/09/2025
'''

import os, math, cmath, string

# E - Entrada
dolar = float(input("Digite o valor em dólares (US$): "))
cotacao = float(input("Digite a cotação atual do dólar (R$/US$): "))

# P - Processamento
real = dolar * cotacao

# S - Saída
print(f"\nUS$ {dolar:.2f} equivalem a R$ {real:.2f}")

os.system("pause")
input()
