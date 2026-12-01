'''
NomeProg.. : T13P17_MConversoes-Davi.py
Descrição...: 17) Menu de Conversões (8 opções).
Author........: Davi Paulino Conceição
Data........: 14/11/2025
'''

import os
import math

cont = 'S'

while cont == 'S':
    opc = ''

    while opc != '0':
        print("\n=== T13P17 - Conversões ===\n")
        print("1 - Celsius → Fahrenheit")
        print("2 - Fahrenheit → Celsius")
        print("3 - Metros → Centímetros")
        print("4 - Centímetros → Metros")
        print("5 - Km/h → m/s")
        print("6 - m/s → Km/h")
        print("7 - Quilos → Gramas")
        print("8 - Gramas → Quilos")
        print("0 - Sair")
        opc = input("\nEscolha: ").strip()

        if opc == '1':
            c = float(input("Celsius: "))
            print((c * 9/5) + 32)

        elif opc == '2':
            f = float(input("Fahrenheit: "))
            print((f - 32) * 5/9)

        elif opc == '3':
            m = float(input("Metros: "))
            print(m * 100)

        elif opc == '4':
            c = float(input("Centímetros: "))
            print(c / 100)

        elif opc == '5':
            km = float(input("Km/h: "))
            print(km / 3.6)

        elif opc == '6':
            ms = float(input("m/s: "))
            print(ms * 3.6)

        elif opc == '7':
            kg = float(input("Quilos: "))
            print(kg * 1000)

        elif opc == '8':
            g = float(input("Gramas: "))
            print(g / 1000)

        elif opc == '0':
            print("\nSaindo...\n")

        else:
            print("Opção inválida!")

    cont = input("Repetir programa (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
