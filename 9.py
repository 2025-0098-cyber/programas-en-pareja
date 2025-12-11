palabra = input("Escribe una palabra: ").lower()
vocales = "aeiou"

for vocal in vocales:
    print(f"{vocal}: {palabra.count(vocal)}")