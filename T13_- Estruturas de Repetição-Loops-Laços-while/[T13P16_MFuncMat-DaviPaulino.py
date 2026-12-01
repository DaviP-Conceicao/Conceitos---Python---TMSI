'''
NomeProg.. : T13P16_MFuncMat-Davi.py
Descrição...: 16) Menu das Funções Matemáticas (20 opções).
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math

cont = 'S'

while cont == 'S':
    opc = ''

    while opc != '0':
        print("\n=== T13P16 - Funções Matemáticas ===\n")
        print("1 - Seno")
        print("2 - Cosseno")
        print("3 - Tangente")
        print("4 - Logaritmo Natural")
        print("5 - Log base 10")
        print("6 - Exponencial")
        print("7 - Raiz Quadrada")
        print("8 - Valor Absoluto")
        print("9 - Número ao Quadrado")
        print("10 - Número ao Cubo")
        print("11 - Fatorial")
        print("12 - Arredondar pra Cima")
        print("13 - Arredondar pra Baixo")
        print("14 - Arredondar Normal")
        print("15 - Converter Graus → Radianos")
        print("16 - Converter Radianos → Graus")
        print("17 - Seno Hiperbólico")
        print("18 - Cosseno Hiperbólico")
        print("19 - Tangente Hiperbólica")
        print("20 - Potência com base e expoente")
        print("0 - Sair do Menu")
        opc = input("\nEscolha: ").strip()

        if opc == '1':
            x = float(input("Número: "))
            print(math.sin(x))

        elif opc == '2':
            x = float(input("Número: "))
            print(math.cos(x))

        elif opc == '3':
            x = float(input("Número: "))
            print(math.tan(x))

        elif opc == '4':
            x = float(input("Número: "))
            print(math.log(x))

        elif opc == '5':
            x = float(input("Número: "))
            print(math.log10(x))

        elif opc == '6':
            x = float(input("Número: "))
            print(math.exp(x))

        elif opc == '7':
            x = float(input("Número: "))
            print(math.sqrt(x))

        elif opc == '8':
            x = float(input("Número: "))
            print(abs(x))

        elif opc == '9':
            x = float(input("Número: "))
            print(x * x)

        elif opc == '10':
            x = float(input("Número: "))
            print(x ** 3)

        elif opc == '11':
            x = int(input("Número: "))
            print(math.factorial(x))

        elif opc == '12':
            x = float(input("Número: "))
            print(math.ceil(x))

        elif opc == '13':
            x = float(input("Número: "))
            print(math.floor(x))

        elif opc == '14':
            x = float(input("Número: "))
            print(round(x))

        elif opc == '15':
            x = float(input("Graus: "))
            print(math.radians(x))

        elif opc == '16':
            x = float(input("Radianos: "))
            print(math.degrees(x))

        elif opc == '17':
            x = float(input("Número: "))
            print(math.sinh(x))

        elif opc == '18':
            x = float(input("Número: "))
            print(math.cosh(x))

        elif opc == '19':
            x = float(input("Número: "))
            print(math.tanh(x))

        elif opc == '20':
            a = float(input("Base: "))
            b = float(input("Expoente: "))
            print(a ** b)

        elif opc == '0':
            print("\nSaindo...\n")

        else:
            print("Opção inválida!")

    cont = input("Repetir programa (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
