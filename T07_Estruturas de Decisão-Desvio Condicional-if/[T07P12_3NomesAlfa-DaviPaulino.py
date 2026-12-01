'''
NomeProg.. : T07P12_3NomesAlfa-DaviPaulino.py
Descrição...: 12) Ordenar 3 nomes em ordem alfabética (sem usar else).
Author........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string

nome1 = input("Primeiro nome: ")
nome2 = input("Segundo nome: ")
nome3 = input("Terceiro nome: ")

if nome1.lower() > nome2.lower():
    aux = nome1
    nome1 = nome2
    nome2 = aux

if nome1.lower() > nome3.lower():
    aux = nome1
    nome1 = nome3
    nome3 = aux

if nome2.lower() > nome3.lower():
    aux = nome2
    nome2 = nome3
    nome3 = aux

print("Ordem alfabética:", nome1, ",", nome2, ",", nome3)

input()
