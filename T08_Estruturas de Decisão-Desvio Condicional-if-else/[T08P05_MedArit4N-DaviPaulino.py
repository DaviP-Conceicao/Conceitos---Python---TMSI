'''
NomeProg.. : T08P05_MedArit4N-DaviPaulino.py
Descrição...: 05) Calcular a média de 4 notas e informar se o aluno foi Aprovado ou Reprovado.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

n1 = float(input("Digite a 1ª nota: "))
n2 = float(input("Digite a 2ª nota: "))
n3 = float(input("Digite a 3ª nota: "))
n4 = float(input("Digite a 4ª nota: "))

media = (n1 + n2 + n3 + n4) / 4

if media >= 6:
    print("Aluno APROVADO! Média:", media)
else:
    print("Aluno REPROVADO! Média:", media)
    
    input()
