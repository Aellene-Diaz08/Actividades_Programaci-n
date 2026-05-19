print(" Examen de admisión ")
n = int(input("Ingresa el número de estudiantes: "))

resultados = []

for i in range(n):
    print(f"\nEstudiante {i + 1}:")
    puntaje_mat = int(input("Puntaje en aptitud matemática (1–5): "))
    puntaje_ver = int(input("Puntaje en aptitud verbal (1–5): "))
    total = puntaje_mat + puntaje_ver
    resultados.append((i + 1, puntaje_mat, puntaje_ver, total))

print("\nResultados:")
for estudiante, pm, pv, total in resultados:
    print(f"Estudiante {estudiante}: Matemáticas={pm}, Verbal={pv}, Total={total}")

prom_mat = sum(r[1] for r in resultados) / n
prom_ver = sum(r[2] for r in resultados) / n
prom_total = sum(r[3] for r in resultados) / n

print("\nPromedios:")
print(f"Aptitud Matemática: {prom_mat:.2f}")
print(f"Aptitud Verbal: {prom_ver:.2f}")
print(f"Total: {prom_total:.2f}")

print("\nEstudiantes con puntaje igual o superior al promedio total:")
for estudiante, _, _, total in resultados:
    if total >= prom_total:
        print(f"Estudiante {estudiante}: Total={total}")

mayor = max(resultados, key=lambda x: x[3])
print(f"\nEl mayor puntaje fue {mayor[3]} obtenido por el estudiante {mayor[0]}")


