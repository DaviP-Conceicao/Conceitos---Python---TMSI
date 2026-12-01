'''
 NomeProg..: T03P14_ArcoTangente2N-DaviPaulinoConceicao.py
 Descrição.: 14) Arco tangente de dois números (atan2(nf, ni))
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
'''

import os
import math
import cmath

#Escrever
nf = float(input("Digite o número final (nf): "))
ni = float(input("Digite o número inicial (ni): "))

#Calcular
resultado = math.atan2(nf, ni)

#Resultado
print(f"\nO arco tangente de (nf={nf}, ni={ni}) é {resultado} radianos")

input()
