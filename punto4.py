print("Ventas de la empresa ")
n = int(input("Número de vendedores: "))
m = int(input("Número de años: "))

ventas = []
for i in range(n):
    fila = []
    print(f"\nVendedor {i + 1}:")
    for j in range(m):
        valor = float(input(f"Ventas en el año {j + 1}: "))
        fila.append(valor)
    ventas.append(fila)

print("\nTotal por vendedor:")
for i in range(n):
    print(f"Vendedor {i + 1}: {sum(ventas[i])}")

print("\nTotal por año:")
for j in range(m):
    print(f"Año {j + 1}: {sum(ventas[i][j] for i in range(n))}")

print("\nGran total:", sum(sum(fila) for fila in ventas))
