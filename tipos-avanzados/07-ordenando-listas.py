numeros = [5, 2, 9, 1, 5, 6]

numeros.sort()  # Ordena la lista en orden ascendente
numeros.sort(reverse=True)  # Ordena la lista en orden descendente

# Crea una nueva lista ordenada sin modificar la original
numeros2 = sorted(numeros)
# Crea una nueva lista ordenada sin modificar la original
numeros3 = sorted(numeros, reverse=True)

print(numeros)


usuarios = [[4, "Chanchito Feliz"], [
    2, "Panchito Triste"], [3, "Juanito Alegre"]]

usuarios.sort()  # Ordena por el primer elemento de cada sublista (ID)

#######

usuarios2 = [["Chanchito Feliz", 4], [
    "Panchito Triste", 2], ["Juanito Alegre", 3]]


def ordena(elemento):
    # Ordena por el segundo elemento de cada sublista (nombre)
    return elemento[1]


usuarios2.sort(key=ordena, reverse=True)  # Ordena por nombre


#######

# Ordena por nombre usando lambda
usuarios2.sort(key=lambda elemento: elemento[1], reverse=True)
