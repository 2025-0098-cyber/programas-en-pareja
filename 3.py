asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []

for materia in asignaturas:
    nota = input(f"¿Qué nota sacaste en {materia}? ")
    notas.append(nota)

for i in range(len(asignaturas)):
    print(f"En {asignaturas[i]} has sacado {notas[i]}")