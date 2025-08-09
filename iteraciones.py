# Recorriendo una lista
print("Lista:")
for fruta in ["manzana", "banana", "pera"]:
    print(fruta)

# Tupla
print("\nTupla:")
for color in ("rojo", "verde", "azul"):
    print(color)

# Diccionario
print("\nDiccionario:")
persona = {"nombre": "Luis", "edad": 25, "ciudad": "Medellín"}
for clave, valor in persona.items():
    print(f"{clave}: {valor}")

# Cadena de texto
print("\nCadena:")
for letra in "Python":
    print(letra)

# Range
print("\nRange 0-4:")
for i in range(5):
    print(i)

# Enumerate
print("\nEnumerate:")
for i, animal in enumerate(["gato", "perro", "conejo"]):
    print(f"{i}: {animal}")

# Zip
print("\nZip:")
nombres = ["Ana", "Juan", "Pedro"]
edades = [22, 35, 19]
for nombre, edad in zip(nombres, edades):
    print(f"{nombre} tiene {edad} años")

# For anidado
print("\nFor anidado:")
for i in range(1, 3):
    for j in range(1, 3):
        print(f"{i} x {j} = {i * j}")
