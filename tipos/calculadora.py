n1 = input("Ingrese el primer número: ")
n2 = input("Ingrese el segundo número: ")

n1 = int(n1)  # Convertir a entero
n2 = int(n2)  # Convertir a entero

suma = n1 + n2  # Sumar los números
resta = n1 - n2
multi = n1 * n2
div = n1 / n2

mensaje = f""" 
Para los numeros {n1} y {n2},
el resultado de la suma es {suma},
la resta es {resta},
la multiplicación es {multi} y
la división es {div}.
"""

print(mensaje)
