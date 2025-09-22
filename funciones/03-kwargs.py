def get_product(**datos):
    print(datos)
    print(datos["nombre"], datos["precio"])


get_product(id=1, nombre="Chanchito", precio=1500)
