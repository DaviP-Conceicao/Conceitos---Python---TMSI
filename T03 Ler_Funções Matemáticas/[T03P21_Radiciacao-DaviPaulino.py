'''
 NomeProg..: T03P21_Radiciacao-DaviPaulinoConceicao.py
 Descrição.: 21) Radiciação de dois números reais (pow(r, (1/i)))
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
 
'''

import os
import math
import cmath
#Escrever
r = float(input("Digite o radicando (número a ser radiciado): "))
i = float(input("Digite o índice da raiz: "))
#Calcular
resultado = math.pow(r, (1/i))

#Resulatado
print(f"\nA raiz {i}-ésima de {r} é {resultado}")

input()
