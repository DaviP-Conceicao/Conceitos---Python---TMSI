'''
NomeProg.. : T12P02_MFunMat-Davi.py
Descrição...: 02) Funções Matemáticas (20 opções)
Author........: Davi Paulino Conceição
Data..........: 14/11/2025
'''

import math
import os

def switch(opc, n):
    match opc:
        case 1:  print("\nRaiz quadrada =", math.sqrt(n))
        case 2:  print("\nRaiz cúbica =", n ** (1/3))
        case 3:  print("\nQuadrado =", n*n)
        case 4:  print("\nCubo =", n*n*n)
        case 5:  print("\nFatorial =", math.factorial(int(n)))
        case 6:  print("\nSeno =", math.sin(math.radians(n)))
        case 7:  print("\nCosseno =", math.cos(math.radians(n)))
        case 8:  print("\nTangente =", math.tan(math.radians(n)))
        case 9:  print("\nLog10 =", math.log10(n))
        case 10: print("\nLog natural =", math.log(n))
        case 11: print("\nValor absoluto =", abs(n))
        case 12: print("\nArredondar =", round(n))
        case 13: print("\nExponencial =", math.exp(n))
        case 14: print("\nInverso =", 1/n)
        case 15: print("\nGraus → Radianos =", math.radians(n))
        case 16: print("\nRadianos → Graus =", math.degrees(n))
        case 17: print("\nSeno hiperbólico =", math.sinh(n))
        case 18: print("\nCosseno hiperbólico =", math.cosh(n))
        case 19: print("\nTangente hiperbólica =", math.tanh(n))
        case 20: print("\nSinal =", "POSITIVO" if n>0 else "NEGATIVO" if n<0 else "ZERO")
        case _:
            print("\n\nOPÇÃO INVÁLIDA!!!")
            print("DIGITE UM NÚMERO ENTRE 1 E 20!")

print("\nMENU - FUNÇÕES MATEMÁTICAS (20 opções)")
print("1)  Raiz quadrada")
print("2)  Raiz cúbica")
print("3)  Quadrado")
print("4)  Cubo")
print("5)  Fatorial")
print("6)  Seno")
print("7)  Cosseno")
print("8)  Tangente")
print("9)  Log base 10")
print("10) Log natural")
print("11) Valor absoluto")
print("12) Arredondar")
print("13) Exponencial")
print("14) Inverso (1/n)")
print("15) Graus → Radianos")
print("16) Radianos → Graus")
print("17) Seno hiperbólico")
print("18) Cosseno hiperbólico")
print("19) Tangente hiperbólica")
print("20) Sinal (+/-)")

opc = int(input("\nEscolha a opção: "))
n   = float(input("Digite um número: "))

switch(opc, n)

input()
