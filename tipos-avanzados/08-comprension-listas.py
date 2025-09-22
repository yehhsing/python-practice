usuarios2 = [["Chanchito Feliz", 4], [
    "Panchito Triste", 2], ["Juanito Alegre", 3]]

nombres = []
for usuario in usuarios2:
    nombres.append(usuario[0])  # Agrega el nombre de cada usuario a la lista
print(nombres)  # Imprime la lista de nombres


# Comprensión de listas, usuario[0] es el nombre, se conoce como el nombre de map
nombres2 = [usuario[0] for usuario in usuarios2]

# filtrar usuarios por ID mayor a 2, se conoce como el nombre de filter
nombres3 = [usuario for usuario in usuarios2 if usuario[1] > 2]

nombres3 = [usuario[1] for usuario in usuarios2 if usuario[1] > 2]


nombres4 = list(map(lambda usuario: usuario[0], usuarios2))

menosUsuarios = list(filter(lambda usuario: usuario[1] > 2, usuarios2))
