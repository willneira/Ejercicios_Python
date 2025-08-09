lista = [10, 15, 20, 5, 30]

def filtrar_pares_suma_mayor(lista):
    # Filtrar solo los números pares
    pares = [num for num in lista if num % 2 == 0]

    # Calcular la suma de los números pares
    suma_pares = sum(pares)

    # Verificar si la suma es mayor a 50
    if suma_pares > 50:
        return pares
    else:
        return "Suma insuficiente"

# Llamada a la función
print(filtrar_pares_suma_mayor(lista))
