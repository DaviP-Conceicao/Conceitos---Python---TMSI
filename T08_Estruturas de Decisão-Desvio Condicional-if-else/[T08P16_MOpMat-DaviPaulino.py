'''
NomeProg.. : T08P16_MOpMat-DaviPaulino.py
Descrição...: 16) Menu para cálculo de operações matemáticas (7 opções).
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

print("==== MENU DE OPERAÇÕES MATEMÁTICAS ====")
print("1 - Adição")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
print("5 - Potenciação")
print("6 - Raiz Quadrada")
print("7 - Resto da Divisão")
print("=======================================")

op = int(input("Escolha uma opção (1-7): "))


if op in [1, 2, 3, 4, 5, 7]:
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))

if op == 1:
    print("Resultado da soma:", n1 + n2)
elif op == 2:
    print("Resultado da subtração:", n1 - n2)
elif op == 3:
    print("Resultado da multiplicação:", n1 * n2)
elif op == 4:
    if n2 != 0:
        print("Resultado da divisão:", n1 / n2)
    else:
        print("Erro: divisão por zero!")
elif op == 5:
    print("Resultado da potenciação:", n1 ** n2)
elif op == 6:
    n = float(input("Digite o número para calcular a raiz quadrada: "))
    if n >= 0:
        print("Raiz quadrada:", math.sqrt(n))
    else:
        print("Número negativo! Use raiz complexa:", cmath.sqrt(n))
elif op == 7:
    print("Resto da divisão:", n1 % n2)
else:
    print("Opção inválida!")
    
    input()
