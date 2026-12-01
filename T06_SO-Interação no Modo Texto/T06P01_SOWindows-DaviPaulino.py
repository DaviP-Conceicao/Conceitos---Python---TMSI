'''
NomeProg.. : T06P01_SOWindows-DaviPaulino.py
Descrição...: 01) Executar comandos do SO Windows via Python (DATE, TIME, MKDIR, CD, COPY, MOVE, etc.)
Author...........: Davi Paulino Conceição
Data.............:  18/10/2025
'''

# Importação das bibliotecas solicitadas
import os
import math
import cmath
import string

# Limpa a tela
os.system("cls")

# a) Data do SO
print("a) Data do Sistema Operacional (DATE)")
os.system("date /t")
print("\n")

# b) Hora do SO
print("b) Hora do Sistema Operacional (TIME)")
os.system("time /t")
print("\n")

# c) Criar diretório/pasta ATP no diretório atual
print("c) Criar diretório/pasta ATP (MKDIR)")
os.system("mkdir C:\\ATP")
print("\n")

# d) Mudar para o diretório criado
print("d) Mudar para o diretório ATP (CD)")
os.system("cd C:\\ATP")
print("\n")

# e) Criar o arquivo Teste.txt com 4 linhas de texto
print("e) Criar arquivo Teste.txt com 4 linhas de texto (COPY CON)")
os.system('echo Linha 1 > C:\\ATP\\Teste.txt')
os.system('echo Linha 2 >> C:\\ATP\\Teste.txt')
os.system('echo Linha 3 >> C:\\ATP\\Teste.txt')
os.system('echo Linha 4 >> C:\\ATP\\Teste.txt')
print("\n")

# f) Listar o conteúdo do arquivo criado
print("f) Listar conteúdo do arquivo Teste.txt (TYPE)")
os.system("type C:\\ATP\\Teste.txt")
print("\n")

# g) Copiar arquivo para o diretório pai mudando o nome
print("g) Copiar arquivo Teste.txt para o diretório pai com nome Teste.doc (COPY)")
os.system("copy C:\\ATP\\Teste.txt C:\\Teste.doc")
print("\n")

# h) Renomear arquivo Teste.txt para Novo.txt
print("h) Renomear Teste.txt para Novo.txt (REN)")
os.system("ren C:\\ATP\\Teste.txt Novo.txt")
print("\n")

# i) Mover o arquivo Teste.doc do diretório pai para ATP
print("i) Mover arquivo Teste.doc para o diretório ATP (MOVE)")
os.system("move C:\\Teste.doc C:\\ATP")
print("\n")

# j) Apagar todos os arquivos do diretório ATP
print("j) Apagar todos os arquivos do diretório ATP (DEL)")
os.system("del C:\\ATP\\*.* /Q")
print("\n")

# k) Eliminar o diretório ATP
print("k) Eliminar diretório ATP (RMDIR)")
os.system("rmdir C:\\ATP")
print("\n")

os.system("pause")

input()
