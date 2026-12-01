'''
NomeProg.. : T14P14_MenuTextoCalc-DaviPaulino.py
Descrição.: 14) Menu com todas as opções anteriores (1 a 13).   [T14P14_MenuTextoCalc.py]
Autor......: Davi Paulino Conceição
'''

import os
import math
import time

os.system('cls')

def pausar():
    input("\nPressione ENTER para continuar...")

op = -1

while op != 0:
    os.system('cls')

    print("\n  MENU: ")
    print("------------------------------------")
    print(" 1) Contagem Crescente (Prog)")
    print(" 2) Contagem Decrescente (Prog)")
    print(" 3) Contagem Crescente (Usuário)")
    print(" 4) Contagem Decrescente (Usuário)")
    print(" 5) Cres/Dec (Usuário)")
    print(" 6) Tabuada")
    print(" 7) Fatorial")
    print(" 8) Tabela ASCII")
    print(" 9) Cronômetro")
    print("10) Relógio Digital")
    print("11) Fibonacci")
    print("12) Rolagem de Palavra")
    print("13) Somatória / Quantidade / Média")
    print(" 0) Sair")
    print("------------------------------------")

    op = int(input("Escolha uma opção: "))
    os.system('cls')
    if op == 1:
        os.system("python T14P01_ContCreProg-DaviPaulino.py")
        pausar()
    elif op == 2:
        os.system("python T14P02_ContDecProg-DaviPaulino.py")
        pausar()
    elif op == 3:
        os.system("python T14P03_ContCreUsu-DaviPaulino.py")
        pausar()
    elif op == 4:
        os.system("python T14P04_ContDecUsu-DaviPaulino.py")
        pausar()
    elif op == 5:
        os.system("python T14P05_ContCreDecUsu-DaviPaulino.py")
        pausar()
    elif op == 6:
        os.system("python T14P06_Tabuada-DaviPaulino.py")
        pausar()
    elif op == 7:
        os.system("python T14P07_Fatorial-DaviPaulino.py")
        pausar()
    elif op == 8:
        os.system("python T14P08_TabASC-DaviPaulino.py")
        pausar()
    elif op == 9:
        os.system("python T14P09_Cronometro-DaviPaulino.py")
        pausar()
    elif op == 10:
        os.system("python T14P10_RelogioDigital-DaviPaulino.py")
        pausar()
    elif op == 11:
        os.system("python T14P11_Fibonacci-DaviPaulino.py")
        pausar()
    elif op == 12:
        os.system("python T14P12_RolDesPal-DaviPaulino.py")
        pausar()
    elif op == 13:
        os.system("python T14P13_SomQuaMed-DaviPaulino.py")
        pausar()
    elif op == 0:
        print("Encerrando menu...")
        time.sleep(1)
    else:
        print("Opção inválida!")
        pausar()
