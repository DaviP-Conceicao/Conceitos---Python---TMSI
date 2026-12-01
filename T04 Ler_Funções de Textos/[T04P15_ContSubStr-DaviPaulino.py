'''
NomeProg..: T04P15_ContSubStr-DaviPaulinoConceição.py
Descrição.: 15) Contar quantas vezes uma substring aparece em uma string (varStr.count()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''
import os
import string

# Entrada de dados
texto = input("Digite um texto: ")
sub = input("Digite a substring a contar: ")

# Processamento — conta as ocorrências
quantidade = texto.count(sub)

# Saída de dados
print("A substring aparece", quantidade, "vez(es) no texto.")
input()