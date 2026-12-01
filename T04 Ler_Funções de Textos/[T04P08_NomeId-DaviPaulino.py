'''
NomeProg..: T04P08_NomeId-DaviPaulinoConceição.py
Descrição.: 08) Mostrar idade no centro da tela
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025

'''

import os
import string

# Entrada
nome = input("Digite seu nome: ")
ano_nasc = int(input("Digite seu ano de nascimento: "))
ano_atual = int(input("Digite o ano atual: "))

# Processamento (idade é a diferença entre anos)
idade = ano_atual - ano_nasc

# Limpa a tela para mostrar apenas o resultado
os.system("cls")

# Saída (mensagem centralizada na tela)
print(f"{nome}, você tem {idade} anos de idade".center(80))

os.system("pause")

input()
