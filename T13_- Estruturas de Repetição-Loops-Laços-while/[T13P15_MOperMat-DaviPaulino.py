'''
NomeProg.. : T13P15_MOperMat-Davi.py
Descrição...: 15) Menu das Operações Matemáticas (7 opções).
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''
import os
import math

cont = 'S'

while cont == 'S':
    opc = ''

    while opc != '0':
        print("\n=== T13P15 - Operações Matemáticas ===\n")
        print("1 - Adição")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        print("5 - Potenciação")
        print("6 - Raiz Quadrada")
        print("7 - Porcentagem")
        print("0 - Sair do Menu")

        opc = input("\nEscolha uma opção: ").strip()

        if opc == '1':
            a = float(input("A: "))
            b = float(input("B: "))
            print(f"Resultado = {a + b}\n")

        elif opc == '2':
            a = float(input("A: "))
            b = float(input("B: "))
            print(f"Resultado = {a - b}\n")

        elif opc == '3':
            a = float(input("A: "))
            b = float(input("B: "))
            print(f"Resultado = {a * b}\n")

        elif opc == '4':
            a = float(input("A: "))
            b = float(input("B: "))
            if b != 0:
                print(f"Resultado = {a / b}\n")
            else:
                print("Divisão por zero não permitida.\n")

        elif opc == '5':
            a = float(input("Base: "))
            b = float(input("Expoente: "))
            print(f"Resultado = {a ** b}\n")

        elif opc == '6':
            a = float(input("Número: "))
            if a >= 0:
                print(f"Resultado = {math.sqrt(a)}\n")
            else:
                print("Não existe raiz real de número negativo.\n")

        elif opc == '7':
            a = float(input("Valor: "))
            p = float(input("Porcentagem (%): "))
            print(f"Resultado = {(a * p) / 100}\n")

        elif opc == '0':
            print("\nSaindo do menu...\n")

        else:
            print("Opção inválida!\n")

    cont = input("Repetir programa (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
