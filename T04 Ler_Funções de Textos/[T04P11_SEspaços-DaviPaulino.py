'''
NomeProg..: T04P11_SEspacos-DaviPaulinoConceição.py
Descrição.: 11) Remover espaços em branco das extremidades de uma frase (varStr.strip()).
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''
import os
import string

# Entrada de dados
frase = input("Digite uma frase com espaços nas extremidades: ")

# Processamento — remove espaços no início e no fim
frase_sem_espacos = frase.strip()

# Saída de dados
print("Frase sem espaços nas extremidades:", frase_sem_espacos)
input()