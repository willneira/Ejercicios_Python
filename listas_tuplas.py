# ===============================
# EJEMPLOS DE LISTAS EN PYTHON
# ===============================
print("=== LISTAS ===")
mi_lista = [1, 2, 3, "hola", True]
print("Lista original:", mi_lista)

# Indexación
print("Elemento en posición 1:", mi_lista[1])

# Slicing
print("Rebanado [1:4]:", mi_lista[1:4])

# Longitud
print("Longitud:", len(mi_lista))

# Modificación
mi_lista[0] = 99
print("Después de modificar el primer elemento:", mi_lista)

# Agregar elementos
mi_lista.append("nuevo")
print("Después de append:", mi_lista)

# Insertar en posición
mi_lista.insert(1, "insertado")
print("Después de insert en posición 1:", mi_lista)

# Eliminar por valor
mi_lista.remove("hola")
print("Después de remove('hola'):", mi_lista)

# Eliminar por índice
eliminado = mi_lista.pop(2)
print("Después de pop(2), eliminado:", eliminado)
print("Lista ahora:", mi_lista)

# Concatenar y duplicar
nueva_lista = mi_lista + [8, 9]
print("Concatenada:", nueva_lista)
print("Duplicada:", mi_lista * 2)

print("\n============================")
# ===============================
# EJEMPLOS DE TUPLAS EN PYTHON
# ===============================
print("=== TUPLAS ===")
mi_tupla = (1, 2, 3, "hola", True)
print("Tupla original:", mi_tupla)

# Indexación
print("Elemento en posición 2:", mi_tupla[2])

# Slicing
print("Rebanado [1:4]:", mi_tupla[1:4])

# Longitud
print("Longitud:", len(mi_tupla))

# Inmutabilidad (esto lanza un error si lo descomentas)
# mi_tupla[0] = 99

# Concatenar y duplicar
nueva_tupla = mi_tupla + (9, 10)
print("Concatenada:", nueva_tupla)
print("Duplicada:", mi_tupla * 2)

# Buscar valor
print("Índice de 'hola':", mi_tupla.index("hola"))

# Contar repeticiones
print("Veces que aparece 3:", mi_tupla.count(3))

print("\n=== FIN DEL EJEMPLO ===")
