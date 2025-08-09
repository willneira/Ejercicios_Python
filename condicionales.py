# Condicional if
edad = 20
if edad >= 18:
    print("Eres mayor de edad.")

# if + else
edad = 15
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")

# if + elif + else
nota = 75
if nota >= 90:
    print("Excelente")
elif nota >= 70:
    print("Aprobado")
else:
    print("Reprobado")

# and / or
edad = 25
tiene_licencia = False
if edad >= 18 and tiene_licencia:
    print("Puedes conducir")
else:
    print("No puedes conducir")

# Comparando cadenas
usuario = "admin"
if usuario == "admin":
    print("Acceso total")
else:
    print("Acceso limitado")

# Comprobando pertenencia
frutas = ["manzana", "banana", "pera"]
if "banana" in frutas:
    print("Sí hay banana")
else:
    print("No hay banana")
