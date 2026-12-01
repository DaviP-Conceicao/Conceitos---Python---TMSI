'''
NomeProg..: T04P20_LstJunta-DaviPaulinoConceição.py
Descrição.: 20) Juntar os elementos de uma lista em uma única string pelo delimitador (varStr.join()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''

import os
import string

# Entrada de dados
lista = input("Digite elementos separados por vírgula: ").split(',')

# Processamento — junta os elementos com espaço após cada vírgula
texto_junto = ' '.join(lista)

# Saída de dados
print("Texto resultante:", texto_junto)

input()
