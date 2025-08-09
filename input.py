# Ejemplo 1: Mayor de edad
edad = int(input("¿Cuántos años tienes? "))

if edad >= 18:
    print("✅ Eres mayor de edad.")
else:
    print("❌ Eres menor de edad.")

print("-" * 30)

# Ejemplo 2: Clasificación de nota
nota = float(input("Ingresa tu nota (0-100): "))

if nota >= 90:
    print("🏆 Excelente")
elif nota >= 70:
    print("✅ Aprobado")
else:
    print("❌ Reprobado")

print("-" * 30)

# Ejemplo 3: Acceso con usuario
usuario = input("Nombre de usuario: ")

if usuario == "admin":
    print("🔐 Acceso total")
elif usuario == "invitado":
    print("👋 Bienvenido, acceso limitado")
else:
    print("⛔ Usuario no reconocido")

print("-" * 30)

# Ejemplo 4: Pregunta con respuesta sí/no
respuesta = input("¿Te gusta Python? (sí/no): ").lower()

if respuesta == "sí":
    print("😄 ¡A mí también!")
elif respuesta == "no":
    print("😥 Bueno, tal vez cambies de opinión.")
else:
    print("❓ No entendí tu respuesta.")
