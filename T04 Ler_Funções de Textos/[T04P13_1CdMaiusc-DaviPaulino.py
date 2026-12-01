'''
NomeProg..: T04P13_1CdMaiusc-DaviPaulinoConceição.py
Descrição.: 13) Converter o primeiro caractere de cada palavra de uma string em maiúscula (varStr.title()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''
import os
import string

# Entrada de dados
frase = input("Digite uma frase: ")

# Processamento — coloca a primeira letra de cada palavra em maiúscula
frase_titulada = frase.title()

# Saída de dados
print("Frase com cada palavra iniciando em maiúscula:", frase_titulada)
input()