numeros = input("Introduce los números ganadores separados por comas: ")
lista = [int(n) for n in numeros.split(",")]
lista.sort()
print("Números ganadores ordenados:", lista)