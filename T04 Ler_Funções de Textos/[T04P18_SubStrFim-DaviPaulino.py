'''
NomeProg..: T04P18_SubStrFim-DaviPaulinoConceição.py
Descrição.: 18) Verificar se uma string termina com uma substring (varStr.endswith()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''

import os
import string

# Entrada de dados
texto = input("Digite um texto: ")
fim = input("Digite a substring final: ")

# Processamento — verifica se o texto termina com a substring
termina = texto.endswith(fim)

# Saída de dados
print("Termina com a substring?", termina)

input()
