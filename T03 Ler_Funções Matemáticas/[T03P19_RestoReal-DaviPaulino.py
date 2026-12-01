'''
 NomeProg..: T03P19_RestoReal-DaviPaulinoConceicao.py
 Descrição.: 19) Resto da divisão de dois números reais (fmod(n1, n2))
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
 
'''

import os
import math
import cmath

#Escrever

n1 = float(input("Digite o primeiro número real: "))
n2 = float(input("Digite o segundo número real: "))

#Calcular

resultado = math.fmod(n1, n2)

#Resulatado
print(f"\nO resto da divisão de {n1} por {n2} é {resultado}")

input()
