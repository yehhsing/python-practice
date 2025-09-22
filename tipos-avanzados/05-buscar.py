mascotas = ["perro", "gato", "pez", "loro", "gato"]

# Devuelve el índice del primer elemento encontrado
print(mascotas.index("pez"))

if "gato" in mascotas:
    print(mascotas.index("gato"))

print(mascotas.count("gato"))  # Devuelve el número de veces que aparece "gato"
