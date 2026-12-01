'''
NomeProg..: T04P16_SubstStr-DaviPaulinoConceição.py
Descrição.: 16) Substituir uma substring em uma string por outra (varStr.replace()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''
import os
import string

# Entrada de dados
texto = input("Digite um texto: ")
antiga = input("Digite a substring a substituir: ")
nova = input("Digite a nova substring: ")

# Processamento — substitui todas as ocorrências
texto_substituido = texto.replace(antiga, nova)

# Saída de dados
print("Texto após substituição:", texto_substituido)
input()
