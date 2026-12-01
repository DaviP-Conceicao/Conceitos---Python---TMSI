'''
 NomeProg..: T03P13_ArcoTangente1N-DaviPaulinoConceicao.py
 Descrição.: 13) Arco tangente de um número (atan(n)) - digite apenas -1, 0 ou 1
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
'''

import os
import math
import cmath

#Escrever
n = float(input("Digite um número (-1, 0 ou 1): "))
resultado = math.atan(n)

#Calcular
print(f"\nO arco tangente de {n} é {resultado} radianos")

input()
