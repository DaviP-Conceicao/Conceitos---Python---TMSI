'''
NomeProg..: T04P21_NomeNascFormStr-DaviPaulinoConceição.py
Descrição.: 21) Digitar nome, idade e ano atual e escrever "FULANO, você nasceu em XXXX" usando format().
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025
'''


import os
import string

# Entrada de dados
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
ano_atual = int(input("Digite o ano atual: "))

# Processamento — calcula o ano de nascimento
ano_nasc = ano_atual - idade

# Saída formatada centralizada
mensagem = "{} , você nasceu em {}".format(nome.upper(), ano_nasc)
print(mensagem.center(60))
input()
