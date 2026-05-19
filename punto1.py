def burbuja_descendente(lista):
    n = len(lista)
    for i in range(n):
        for j in range(n - 1):
            if lista[j] < lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


# Interacción con el usuario
print("Ordenamiento burbuja descendente ")
n = int(input("¿Cuántos números quieres ordenar? "))
numeros = []

for i in range(n):
    valor = int(input(f"Ingresa el número {i + 1}: "))
    numeros.append(valor)

print("\nLista original:", numeros)
ordenada = burbuja_descendente(numeros)
print("Lista ordenada de mayor a menor:", ordenada)


