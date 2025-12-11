import math

entrada = input("Introduce números separados por comas: ")
numeros = [float(n) for n in entrada.split(",")]

media = sum(numeros) / len(numeros)
desviacion = math.sqrt(sum((x - media) ** 2 for x in numeros) / len(numeros))

print("Media:", round(media, 2))
print("Desviación típica:", round(desviacion, 2))