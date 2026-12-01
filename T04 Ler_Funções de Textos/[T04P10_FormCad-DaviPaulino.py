'''
NomeProg..: T04P10_FormCad-DaviPaulinoConceição.py
Descrição.: 10) Formulário de cadastro com múltiplos campos
Author.....: Davi Paulino Conceição
Data.......:  28/09/2025

'''

import os
import string

# Entrada de dados do formulário
nome = input("Nome: ")
rua = input("Rua: ")
nro = input("Número: ")
bairro = input("Bairro: ")
cidade = input("Cidade: ")
estado = input("Estado: ")
cep = input("CEP: ")
telefone = input("Telefone: ")
sexo = input("Sexo: ")
profissao = input("Profissão: ")
rg = input("RG: ")
cpf = input("CPF: ")
salario = float(input("Salário: R$ "))
filhos = int(input("Número de filhos: "))

# Limpa a tela para exibir só o resultado formatado
os.system("cls")

# Saída centralizada
print("\n*** CADASTRO ***\n".center(80))
print(f"Nome: {nome}".center(80))
print(f"Endereço: {rua}, {nro}, {bairro}, {cidade}-{estado}".center(80))
print(f"CEP: {cep} | Telefone: {telefone}".center(80))
print(f"Sexo: {sexo} | Profissão: {profissao}".center(80))
print(f"RG: {rg} | CPF: {cpf}".center(80))
print(f"Salário: R$ {salario:,.2f}".center(80))
print(f"Número de filhos: {filhos}".center(80))

os.system("pause")

input()
