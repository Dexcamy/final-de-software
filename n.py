total_lineas = 0
total_palabras = 0

with open("diario.txt", "r") as archivo:
    for linea in archivo:
        total_lineas += 1
        total_palabras += len(linea.split())

print(f"El archivo tiene {total_lineas} líneas y {total_palabras} palabras.")
