'''
NomeProg.. : T08P14_CatAtleta-DaviPaulino.py
Descrição...: 14) Verificar a categoria de um atleta conforme a idade.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

idade = int(input("Digite a idade do atleta: "))

if idade < 7:
    categoria = "Sem categoria"
elif idade <= 9:
    categoria = "Dente de Leite"
elif idade <= 12:
    categoria = "Mirim"
elif idade <= 15:
    categoria = "Infantil"
elif idade <= 18:
    categoria = "Juvenil"
elif idade <= 21:
    categoria = "Júnior"
else:
    categoria = "Profissional"

print("Categoria:", categoria)

input()
