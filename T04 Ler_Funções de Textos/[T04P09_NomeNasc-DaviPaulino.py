'''
NomeProg..: T04P09_NomeNasc-DaviPaulinoConceição.py
Descrição.: 09) Mostrar ano de nascimento no centro da tela
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025

'''

import os
import string

# Entrada
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
ano_atual = int(input("Digite o ano atual: "))

# Processamento
ano_nasc = ano_atual - idade

# Limpa a tela
os.system("cls")

# Saída
print(f"{nome}, você nasceu em {ano_nasc}".center(80))

os.system("pause")

input()
