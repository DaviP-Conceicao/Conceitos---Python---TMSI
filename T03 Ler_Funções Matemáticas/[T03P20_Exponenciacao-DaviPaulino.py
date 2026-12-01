'''
 NomeProg..: T03P20_Exponenciacao-DaviPaulinoConceicao.py
 Descrição.: 20) Exponenciação de dois números reais (pow(b, e))
 Author.....: Davi Paulino Conceição
 Data.......: 17/09/2025
 
'''
import os
import math
import cmath
#Escrever

b = float(input("Digite a base: "))
e = float(input("Digite o expoente: "))

#Calcular

resultado = math.pow(b, e)

#resultado
print(f"\nO resultado de {b} elevado a {e} é {resultado}")

input()
