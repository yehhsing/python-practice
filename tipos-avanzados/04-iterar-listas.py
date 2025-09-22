mascotas = ["perro", "gato", "pez", "loro"]

for mascota in mascotas:
    print(f"Me gusta el {mascota}")

for mascota in enumerate(mascotas):
    print(mascota)

for indice, mascota in enumerate(mascotas):
    print(indice, mascota)
