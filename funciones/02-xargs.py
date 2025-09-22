def suma(*numeros):
    resultado = 0
    for numero in numeros:
        resultado += numero
    print(f"La suma es: {resultado}")


suma(5, 3)
suma(5, 3, 2, 1)
