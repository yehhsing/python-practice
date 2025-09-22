mascotas = ["perro", "gato", "pez", "gato", "loro", "perro"]

mascotas.insert(2, "hamster")  # Agrega "hamster" en la posición 2
mascotas.append("tortuga")  # Agrega "tortuga" al final de la lista

mascotas.remove("gato")  # Elimina la primera ocurrencia de "gato"

mascotas.pop()  # Elimina el último elemento de la lista (tortuga)
mascotas.pop(3)  # Elimina el elemento en la posición 3 (loro)

del mascotas[0]  # Elimina el elemento en la posición 0

mascotas.clear()  # Elimina todos los elementos de la lista

print(mascotas)
