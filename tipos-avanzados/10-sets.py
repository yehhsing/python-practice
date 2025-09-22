# set significa un conjunto de elementos únicos (grupo o conjunto)

primer = {1, 2, 3, 4, 5}

primer.add(6)  # Agrega un elemento al conjunto
primer.remove(1)  # Elimina un elemento del conjunto

segundo = [3, 4, 5]
segundo = set(segundo)  # Convierte una lista a un conjunto

print(primer | segundo)  # Unión de conjuntos, imprime {2, 3, 4, 5, 6}
print(primer & segundo)  # Intersección de conjuntos, imprime {3, 4, 5}
print(primer - segundo)  # Diferencia de conjuntos, imprime {2, 6}
print(primer ^ segundo)  # Diferencia simétrica, imprime {2, 6}


if 5 in segundo:  # Verifica si un elemento está en el conjunto
    print("5 está en el conjunto segundo")
