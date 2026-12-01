'''
NomeProg.. : T12P03_MConv-Davi.py
Descrição...: 03) Conversões (8 opções)
Author........: Davi Paulino Conceição
Data..........: 14/11/2025

'''
import math
import os

def switch(opc, v):
    match opc:
        case 1: print("\nCelsius → Fahrenheit =", v*1.8 + 32)
        case 2: print("\nFahrenheit → Celsius =", (v-32)/1.8)
        case 3: print("\nKm → Milhas =", v*0.62137)
        case 4: print("\nMilhas → Km =", v/0.62137)
        case 5: print("\nKg → Libras =", v*2.20462)
        case 6: print("\nLibras → Kg =", v/2.20462)
        case 7: print("\nSeg → Min =", v/60)
        case 8: print("\nMin → Seg =", v*60)
        case _:
            print("\n\nOPÇÃO INVÁLIDA!!!")
            print("DIGITE UM NÚMERO ENTRE 1 E 8!")

print("\nMENU - CONVERSÕES")
print("1) Celsius → Fahrenheit")
print("2) Fahrenheit → Celsius")
print("3) Km → Milhas")
print("4) Milhas → Km")
print("5) Kg → Libras")
print("6) Libras → Kg")
print("7) Seg → Min")
print("8) Min → Seg")

opc = int(input("\nEscolha a opção: "))
v   = float(input("Valor: "))

switch(opc, v)

input()
