'''
NomeProg.. : T09P08_MFunMat-DaviPaulino.py
Descrição...: 08) Menu de funções matemáticas (20 opções) usando if/elif/else.
Author........: Davi Paulino
Data.........: 31/10/2025
'''

import os
import math
import cmath
import string

print("==== MENU DE FUNÇÕES MATEMÁTICAS ====")
print("1 - Seno")
print("2 - Cosseno")
print("3 - Tangente")
print("4 - Log10")
print("5 - Log natural")
print("6 - Fatorial")
print("7 - Exponencial")
print("8 - Valor absoluto")
print("9 - Arredondar")
print("10 - Piso")
print("11 - Teto")
print("12 - Raiz cúbica")
print("13 - Graus→Radianos")
print("14 - Radianos→Graus")
print("15 - Hipotenusa")
print("16 - Potência")
print("17 - Módulo complexo")
print("18 - Parte real")
print("19 - Parte imaginária")
print("20 - Raiz quadrada (complexa se necessário)")
print("=====================================")

op = int(input("Escolha uma opção (1-20): "))

if op in [1,2,3,4,5,7,8,9,10,11,12,13,14,20]:
    x = float(input("Digite o valor de x: "))

if op == 1:
    print("Seno:", math.sin(math.radians(x)))
elif op == 2:
    print("Cosseno:", math.cos(math.radians(x)))
elif op == 3:
    print("Tangente:", math.tan(math.radians(x)))
elif op == 4:
    print("Log base 10:", math.log10(x))
elif op == 5:
    print("Log natural:", math.log(x))
elif op == 6:
    n = int(input("Digite inteiro para fatorial: "))
    print("Fatorial:", math.factorial(n))
elif op == 7:
    print("Exponencial:", math.exp(x))
elif op == 8:
    print("Valor absoluto:", abs(x))
elif op == 9:
    print("Arredondado:", round(x))
elif op == 10:
    print("Piso:", math.floor(x))
elif op == 11:
    print("Teto:", math.ceil(x))
elif op == 12:
    print("Raiz cúbica:", math.copysign(abs(x)**(1/3), x))
elif op == 13:
    print("Graus → Radianos:", math.radians(x))
elif op == 14:
    print("Radianos → Graus:", math.degrees(x))
elif op == 15:
    co = float(input("Cateto oposto: "))
    ca = float(input("Cateto adjacente: "))
    print("Hipotenusa:", math.hypot(co, ca))
elif op == 16:
    y = float(input("Digite valor de y: "))
    print("x^y =", math.pow(x,y))
elif op == 17:
    z = complex(input("Digite número complexo (ex: 3+4j): "))
    print("Módulo:", abs(z))
elif op == 18:
    z = complex(input("Digite número complexo: "))
    print("Parte real:", z.real)
elif op == 19:
    z = complex(input("Digite número complexo: "))
    print("Parte imaginária:", z.imag)
elif op == 20:
    if x >= 0:
        print("Raiz quadrada:", math.sqrt(x))
    else:
        print("Raiz complexa:", cmath.sqrt(x))
else:
    print("Opção inválida!")
    
    input()
