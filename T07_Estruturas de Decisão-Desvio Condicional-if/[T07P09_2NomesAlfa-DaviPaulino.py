'''
NomeProg.. : T07P09_2NomesAlfa-DaviPaulino.py
Descrição...: 09) Ordenar 2 nomes em ordem alfabética (sem usar else).
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

nome1 = input("Primeiro nome: ")
nome2 = input("Segundo nome: ")

if nome1.lower() > nome2.lower():
    aux = nome1
    nome1 = nome2
    nome2 = aux

print("Ordem alfabética:", nome1, ",", nome2)

input ()
