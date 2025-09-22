lista = [1, 2, 3, 4]
print(*lista)  # Desempaqueta la lista, imprime 1 2 3 4


def n(n1, n2, n3):
    print(n1, n2, n3)


lista2 = [5, 6]
combinada = [*lista, *lista2]  # Desempaqueta ambas listas
n(*combinada)  # Desempaqueta la lista combinada, imprime 1 2 3 4 5 6

punto1 = {"x": 10, "y": 20}
punto2 = {"y": 30}
punto_combinado = {**punto1, "lala": "hola mundo", **
                   punto2, "z": "50"}  # Desempaqueta ambos diccionarios
