'''
NomeProg..: T04P14_IndStr-DaviPaulinoConceição.py
Descrição.: 14) Retornar o índice da primeira ocorrência de uma substring (-1 quando não encontrada) (varStr.find()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''
import os
import string

# Entrada de dados
texto = input("Digite um texto: ")
sub = input("Digite a substring a procurar: ")

# Processamento — procura a posição da substring
indice = texto.find(sub)

# Saída de dados
print("Índice da primeira ocorrência:", indice)
input()