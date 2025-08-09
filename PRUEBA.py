print("Bienvenido al sistema.\n")

print("¿Cuál es tu nombre?")
nombre = input("> ")

print("\n¿Qué edad tienes?")
edad = input("> ")

#print(f"\nHola {nombre}, tienes {edad} años.")


#-- ensayos con input y condicional if
print("programa becas.\n")
print("Introduce distancia en km")
distancia_escuela = int(input("> "))
#print(distancia)
numero_hermanos=int(input("introduce numero hermanos:\n"))
#print(numero_hermanos)
salario_familia=int(input("introduce salario.\n"))
#print(salario_familia)
if distancia_escuela>40 and numero_hermanos>2 or salario_familia<=20000:
    print("TIENES BECA")
else:
    print("NO TIENES DERECHO")