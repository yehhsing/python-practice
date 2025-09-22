numeros = (1, 2, 3) + (4, 5, 6)  # Concatenación de tuplas

print(numeros)

punto = tuple([1, 2])  # Conversión de lista a tupla

# numeros.pop()  # Elimina el último elemento de la tupla (no se puede hacer, las tuplas son inmutables)

menosNumeros = numeros[:2]

print(menosNumeros)  # Imprime los primeros dos elementos de la tupla

primero, segundo, *otros = numeros  # Desempaquetado de tupla
print(primero, segundo)  # Imprime los dos primeros elementos
print(otros)  # Imprime el resto de los elementos

for n in numeros:  # Iteración sobre los elementos de la tupla
    print(n)

listaNumeros = list(numeros)  # Conversión de tupla a lista
listaNumeros.append(7)  # Agrega un elemento a la lista
