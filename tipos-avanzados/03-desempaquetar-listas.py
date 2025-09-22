numeros = [1, 2, 3, 4, 5]

# feo!
# primero = numeros[0]
# segundo = numeros[1]
# tercero = numeros[2]

primero, segundo, tercero, cuarto, quinto = numeros

# resto es una lista con el resto de elementos
primero, segundo, *resto, penultimo, ultimo = numeros

print(primero, segundo, resto, penultimo, ultimo)
