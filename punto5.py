print("Tabla de clasificación ")
equipos = int(input("Número de equipos: "))

tabla = []
for i in range(equipos):
    print(f"\nEquipo {i + 1}:")
    codigo = input("Código del equipo: ")
    ganados = int(input("Partidos ganados: "))
    empatados = int(input("Partidos empatados: "))
    jugados = ganados + empatados + int(input("Partidos perdidos: "))
    puntos = ganados * 3 + empatados
    tabla.append((codigo, jugados, ganados, empatados, puntos))

tabla.sort(key=lambda x: x[4], reverse=True)

print("\nCódigo | PJ | PG | PE | Pts")
for t in tabla:
    print(f"{t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]}")
