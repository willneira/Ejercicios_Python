# ===============================
# EJEMPLOS DE DICCIONARIOS EN PYTHON
# ===============================
print("=== DICCIONARIOS ===")

# Crear un diccionario
persona = {
    "nombre": "Juan",
    "edad": 30,
    "ciudad": "Bogotá"
}
print("Diccionario original:", persona)

# Acceder a un valor por su clave
print("Nombre:", persona["nombre"])

# Usar get() para evitar errores si la clave no existe
print("Profesión (con get):", persona.get("profesion", "No especificado"))

# Modificar un valor
persona["edad"] = 31
print("Edad modificada:", persona)

# Agregar un nuevo par clave-valor
persona["profesion"] = "Ingeniero"
print("Diccionario con nueva clave:", persona)

# Eliminar una clave con del
del persona["ciudad"]
print("Después de eliminar 'ciudad':", persona)

# Ver todas las claves
print("Claves:", list(persona.keys()))

# Ver todos los valores
print("Valores:", list(persona.values()))

# Ver todos los ítems (pares clave-valor)
print("Ítems:", list(persona.items()))

# Recorrer el diccionario
print("\nRecorriendo el diccionario:")
for clave, valor in persona.items():
    print(f"{clave}: {valor}")

# Comprobar si una clave existe
if "nombre" in persona:
    print("\nLa clave 'nombre' existe en el diccionario.")

# Diccionario anidado (valores que también son diccionarios)
estudiante = {
    "nombre": "Ana",
    "notas": {
        "matemáticas": 90,
        "lengua": 85
    }
}
print("\nDiccionario anidado:", estudiante)
print("Nota en matemáticas:", estudiante["notas"]["matemáticas"])
