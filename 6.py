asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
repetir = []

for materia in asignaturas:
    nota = float(input(f"¿Qué nota sacaste en {materia}? "))
    if nota < 60:
        repetir.append(materia)

print("Debes repetir:", repetir)