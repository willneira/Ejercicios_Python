# Lista inicial
colores = ['rojo', 'azul']

print("Colores iniciales:", colores)

# Entrada del usuario (varios colores separados por comas)
nuevos = input("Introduce nuevos colores separados por comas:\n> ")

# Convertimos la cadena en una lista usando split
lista_nuevos = nuevos.split(",")

# Limpiamos espacios
lista_nuevos = [color.strip() for color in lista_nuevos]

# Usamos extend para agregar los nuevos colores
colores.extend(lista_nuevos)

# Mostramos la lista final
print("\nLista actualizada de colores:")
print(colores)
