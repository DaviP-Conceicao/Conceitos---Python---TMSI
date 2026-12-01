print("Olá mundo !")
print("Olá \nmundo")
print("Olá", end=" ")
print("mundo!")
print()
print("A", end=" ")
print("B", end=" ")
print("C")  
print("C")
print("A\nB\nC\n")
print()

valor = 10535.30

# Formato americano: vírgula milhar, ponto decimal
valorformatado = f"R$ {valor:,.2f}"
print(valorformatado)  # R$ 10,535.30

print()

# Formato brasileiro: ponto milhar, vírgula decimal
valorformatado = f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
print(valorformatado)  # R$ 10.535,30
input()
