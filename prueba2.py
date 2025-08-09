print("asignatura 2017")
print("INFORMATICA - SOFTWARE - FINANIERO")
asignatura =input("escoge tu tema:\n> ")
if asignatura in ("INFORMATICA", "SOFTWARE", "FINANCIERO"):
    print("tema elegido " + asignatura)
else:
    print("NO EXISTE ESTE TEMA")
nombre = input("¿Cómo te llamas?\n> ")
print("Bienvenido", nombre)
# o:
print("Bienvenido " + nombre)
# o:
print(f"Bienvenido {nombre}")

