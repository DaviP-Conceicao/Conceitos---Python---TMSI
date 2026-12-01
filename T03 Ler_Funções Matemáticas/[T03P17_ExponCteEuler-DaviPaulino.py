'''
 NomeProg..: T03P17_ExponCteEuler-DaviPaulinoConceicao.py
 Descrição.: 17) Constante 'e' elevada a um número (exp(x))
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
 
'''

import os
import math
import cmath

#Escrever

x = float(input("Digite um número real: "))

#Calcular
resultado = math.exp(x)

#Resultado
print(f"\nO valor de e elevado a {x} é {resultado}")

input()
