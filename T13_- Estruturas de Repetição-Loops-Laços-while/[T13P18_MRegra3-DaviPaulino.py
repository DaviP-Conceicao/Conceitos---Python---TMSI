'''
NomeProg.. : T13P18_MRegra3-Davi.py
Descrição...: 18) Menu das Regras de 3 (4 grupos x 3 opções).
Author........: Davi Paulino Conceição
Data........: 14/11/2025

'''
import os
import math

cont = 'S'

while cont == 'S':
    opc = ''

    while opc != '0':
        print("\n=== T13P18 - Regras de 3 ===\n")
        print("1 - Porcentagem")
        print("2 - Velocidade Média")
        print("3 - Consumo Médio")
        print("4 - Circuito Simples (Lei de Ohm)")
        print("0 - Sair")
        opc = input("\nEscolha: ").strip()

        if opc == '1':
            sub = ''
            while sub != '0':
                print("\n--- Porcentagem ---")
                print("1 - Quanto é P% de X")
                print("2 - X é quantos % de Y")
                print("3 - Aumento/Desconto Percentual")
                print("0 - Voltar")
                sub = input("\nEscolha: ").strip()

                if sub == '1':
                    x = float(input("Valor: "))
                    p = float(input("Percentual: "))
                    print((x * p) / 100)

                elif sub == '2':
                    x = float(input("Parte: "))
                    y = float(input("Total: "))
                    print((x * 100) / y)

                elif sub == '3':
                    x = float(input("Valor inicial: "))
                    p = float(input("Percentual: "))
                    print(x + (x * p / 100))

        elif opc == '2':
            sub = ''
            while sub != '0':
                print("\n--- Velocidade Média ---")
                print("1 - v = d/t")
                print("2 - d = v * t")
                print("3 - t = d/v")
                print("0 - Voltar")
                sub = input("\nEscolha: ").strip()

                if sub == '1':
                    d = float(input("Distância: "))
                    t = float(input("Tempo: "))
                    print(d / t)

                elif sub == '2':
                    v = float(input("Velocidade: "))
                    t = float(input("Tempo: "))
                    print(v * t)

                elif sub == '3':
                    d = float(input("Distância: "))
                    v = float(input("Velocidade: "))
                    print(d / v)

        elif opc == '3':
            sub = ''
            while sub != '0':
                print("\n--- Consumo Médio ---")
                print("1 - km/l = km / litros")
                print("2 - litros usados = km / (km/l)")
                print("3 - km percorridos = (km/l) * litros")
                print("0 - Voltar")
                sub = input("\nEscolha: ").strip()

                if sub == '1':
                    km = float(input("Km: "))
                    l = float(input("Litros: "))
                    print(km / l)

                elif sub == '2':
                    km = float(input("Km: "))
                    cons = float(input("Km/l: "))
                    print(km / cons)

                elif sub == '3':
                    cons = float(input("Km/l: "))
                    l = float(input("Litros: "))
                    print(cons * l)

        elif opc == '4':
            sub = ''
            while sub != '0':
                print("\n--- Circuito Simples (Lei de Ohm) ---")
                print("1 - V = R * I")
                print("2 - R = V / I")
                print("3 - I = V / R")
                print("0 - Voltar")
                sub = input("\nEscolha: ").strip()

                if sub == '1':
                    r = float(input("Resistência: "))
                    i = float(input("Corrente: "))
                    print(r * i)

                elif sub == '2':
                    v = float(input("Tensão: "))
                    i = float(input("Corrente: "))
                    print(v / i)

                elif sub == '3':
                    v = float(input("Tensão: "))
                    r = float(input("Resistência: "))
                    print(v / r)

        elif opc == '0':
            print("\nSaindo...\n")

        else:
            print("Opção inválida!")

    cont = input("Repetir programa (S/N)? ").strip().upper()
    while cont not in ('S','N'):
        cont = input("Digite S ou N: ").strip().upper()

print("\nPrograma finalizado!\n")

input()
