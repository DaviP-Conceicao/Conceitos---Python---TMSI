''''
# NomeProg.....: T02P19_Radiciacao-DaviPaulino.py
# Descricao....: 19) Radiciação de dois (2) Números Reais (** - radicando e índice). [T02P19_Radiciacao-DaviPaulino.py]
# Autor........: Davi Paulino Conceição
#Data..........: 05/09/2025
'''

# Ler
radicando = float(input("Digite o radicando (número real): "))
indice = float(input("Digite o índice da raiz (número real): "))

# Calcular
radiciacao = radicando ** (1/indice)

# Escrever
print("A raiz com índice", indice, "do número", radicando, "é:", radiciacao)
input()
