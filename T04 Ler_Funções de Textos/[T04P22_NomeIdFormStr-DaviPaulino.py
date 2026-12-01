'''
NomeProg..: T04P22_NomeIdFormStr-DaviPaulinoConceição.py
Descrição.: 22) Digitar nome, ano de nascimento e ano atual e escrever "FULANO, você tem XX anos de idade" usando f-string.
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''


import os
import string

# Entrada de dados
nome = input("Digite seu nome: ")
ano_nasc = int(input("Digite o ano de nascimento: "))
ano_atual = int(input("Digite o ano atual: "))

# Processamento — calcula a idade
idade = ano_atual - ano_nasc

# Saída formatada
mensagem = f"{nome.upper()}, você tem {idade} anos de idade"
print(mensagem.center(60))

input()
