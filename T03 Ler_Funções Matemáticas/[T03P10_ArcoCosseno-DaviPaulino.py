'''
 NomeProg..: T03P10_ArcoCosseno-DaviPaulinoConceicao.py
 Descrição.: 10) Arco cosseno de um número (acos(n)) - digite apenas -1, 0 ou 1
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
'''

import os
import math
import cmath

#Escrever
n1 = float(input("Digite um número (-1, 0 ou 1): "))
resultado = math.acos(n1)

#Calcular
print(f"\nO arco cosseno de {n1} é {resultado} radianos")

input()
