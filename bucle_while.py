# Contador del 1 al 5

print("Ejemplo 1: Contador")
contador = 1
while contador <= 5:
    print("Contador:", contador)
    contador += 1

print("-" * 30)

# Contraseña
print("Ejemplo 2: Contraseña")
contraseña = ""
while contraseña != "secreta":
    contraseña = input("Introduce la contraseña: ")
print("✅ Contraseña correcta.")

print("-" * 30)

# Bucle infinito con break
print("Ejemplo 3: break para salir")
while True:
    texto = input("Escribe 'salir' para terminar: ")
    if texto == "salir":
        print("👋 Fin del programa.")
        break

print("-" * 30)

# continue para saltar vuelta
print("Ejemplo 4: Validación con continue")
while True:
    edad = int(input("Ingresa tu edad: "))
    if edad < 0:
        print("❌ Edad inválida. Intenta de nuevo.")
        continue
    print("Edad aceptada:", edad)
    break

import os
import time

print("Este mensaje desaparecerá en 3 segundos...")
time.sleep(3)  # Espera 3 segundos

# Limpiar la consola según el sistema operativo
if os.name == 'nt':
    os.system('cls')     # Windows
else:
    os.system('clear')   # macOS o Linux
print("✅ Consola limpia.")    
