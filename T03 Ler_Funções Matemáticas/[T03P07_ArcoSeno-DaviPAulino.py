'''
 NomeProg..: T03P07_ArcoSeno-DaviPaulinoConceicao.py
 Descrição.: 07) Arco seno de um número (asin(n)) - digite apenas -1, 0 ou 1
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
 
'''
import os
import math
import cmath

#Escrever

n = float(input("Digite um número (-1, 0 ou 1): "))
resultado = math.asin(n)

#Calcular
print(f"\nO arco seno de {n} é {resultado} radianos")

input()
