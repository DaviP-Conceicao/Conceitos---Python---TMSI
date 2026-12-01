'''
NomeProg.. : T05P03_MediaPonderada - DaviPaulinoConceição.py
Descrição..: 03) Média ponderada de quatro notas (pesos 1,2,3,4)
Author......: Davi Paulino Conceição
Data........: 26/09/2025

'''

import os, math, cmath, string

# E - Entrada
n1 = float(input("Digite a 1ª nota: "))
n2 = float(input("Digite a 2ª nota: "))
n3 = float(input("Digite a 3ª nota: "))
n4 = float(input("Digite a 4ª nota: "))

# P - Processamento
media_ponderada = (n1*1 + n2*2 + n3*3 + n4*4) / (1+2+3+4)

# S - Saída
print(f"\nMédia ponderada = {media_ponderada:.2f}")

os.system("pause")

input()
