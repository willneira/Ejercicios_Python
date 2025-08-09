print("==== Programa para loguear usuario con if ====")
print("\n==================")
print("ingresa nombre de usuario")
usuario = input("Nombre de usuario: ").lower()

if usuario == "admin":
    print("🔐 Acceso total")
elif usuario == "invitado":
    print("👋 Bienvenido, acceso limitado")
else:
    print("⛔ Usuario no reconocido")
print("ingresa contraseña")
contraseña = int(input("> "))
if contraseña == 1234:
   print("puedes ingresar")
elif contraseña == " ":
    print("no puede quedar vacio")
elif contraseña == "":
    print("no pueden ser letras")
else: 
    print("contraseña invalida") 
       
