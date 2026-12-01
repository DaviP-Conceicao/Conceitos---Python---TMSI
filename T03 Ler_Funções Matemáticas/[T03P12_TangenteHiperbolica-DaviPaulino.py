'''
 NomeProg..: T03P12_TangenteHiperbolica-DaviPaulinoConceicao.py
 Descrição.: 12) Tangente hiperbólica de um número (tanh(a))
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
 
'''

import os
import math
import cmath

#Escrever
a = float(input("Digite um número real: "))
resultado = math.tanh(a)

#Calcular
print(f"\nA tangente hiperbólica de {a} é {resultado}")

input()
