'''
NomeProg..: T04P17_SubStrInicio-DaviPaulinoConceição.py
Descrição.: 17) Verificar se uma string começa com uma substring (varStr.startswith()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''

import os
import string

# Entrada de dados
texto = input("Digite um texto: ")
inicio = input("Digite a substring inicial: ")

# Processamento — verifica se o texto começa com a substring
comeca = texto.startswith(inicio)

# Saída de dados
print("Começa com a substring?", comeca)

input()
