'''
NomeProg.. : T07P15_Menu1-DaviPaulino.py
Descrição...: 15) Criar um menu com 3 opções: Somar 2 números, Raiz quadrada de um número, e Finalizar 
Autor........: Davi Paulino Conceição
Data..........: 24/10/2025
'''

import os, math, cmath, string  


print("\n--- MENU DE OPERAÇÕES MATEMÁTICAS ---")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
print("5 - Potência")
print("6 - Raiz Quadrada")
print("7 - Módulo (valor absoluto)")


op = int(input("Escolha uma opção (1 a 7): "))


if op == 1:
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    print("Resultado da soma =", a + b)


if op == 2:
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    print("Resultado da subtração =", a - b)


if op == 3:
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    print("Resultado da multiplicação =", a * b)


if op == 4:
    a = float(input("Digite o dividendo: "))
    b = float(input("Digite o divisor: "))
    if b != 0:
        print("Resultado da divisão =", a / b)
    if b == 0:
        print("Erro: divisão por zero!")


if op == 5:
    a = float(input("Digite a base: "))
    b = float(input("Digite o expoente: "))
    print("Resultado da potência =", math.pow(a, b))


if op == 6:
    a = float(input("Digite um número: "))
    if a >= 0:
        print("Raiz quadrada =", math.sqrt(a))
    if a < 0:
        print("Raiz quadrada complexa =", cmath.sqrt(a))


if op == 7:
    a = float(input("Digite um número: "))
    print("Módulo =", abs(a))
    
    input()
