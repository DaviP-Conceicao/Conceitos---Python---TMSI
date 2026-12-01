'''
NomeProg.. : T09P05_CatAtleta-DaviPaulino.py
Descrição...: 05) Verificar a categoria de um atleta usando if/elif/else.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

# Entrada de dados
idade = int(input("Digite a idade do atleta: "))

# Processamento usando if/elif/else
if idade < 7:
    print("Categoria: ---")
elif 7 <= idade <= 9:
    print("Categoria: Dente de Leite")
elif 10 <= idade <= 12:
    print("Categoria: Mirim")
elif 13 <= idade <= 15:
    print("Categoria: Infantil")
elif 16 <= idade <= 18:
    print("Categoria: Juvenil")
elif 19 <= idade <= 21:
    print("Categoria: Júnior")
else:
    print("Categoria: Profissional")
    input()
