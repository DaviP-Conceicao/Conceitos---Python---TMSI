'''
NomeProg.. : T07P05_MedArit4N-DaviPaulino.py
Descrição...: 05) Calcular a Média Aritmética de 4 notas e verificar se o aluno foi Aprovado ou Reprovado.
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
n4 = float(input("Nota 4: "))

media = (n1 + n2 + n3 + n4) / 4

if media >= 6:
    print("Aprovado! Média =", media)
if media < 6:
    print("Reprovado! Média =", media)
    
    input()
