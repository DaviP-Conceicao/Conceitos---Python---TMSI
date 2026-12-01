'''
NomeProg.. : T10P05_MedArit4N-DaviPaulino.py
Descrição...: 05) Calcular a Média Aritmética de 4 notas e escrever se o aluno foi Aprovado ou Reprovado (média menor que 6).
Autor...........: Davi Paulino Conceição
Data.............: 07/11/2025

'''

import os, math, cmath, string


n1 = float(input("Digite a 1ª nota: "))  
n2 = float(input("Digite a 2ª nota: "))  
n3 = float(input("Digite a 3ª nota: "))  
n4 = float(input("Digite a 4ª nota: "))  

media = (n1 + n2 + n3 + n4) / 4  
resultado = "Aprovado" if (media >= 6) else "Reprovado"  

print(f"Média: {media:.1f} - {resultado}") 

input()
