# numero = 1

# while numero < 100:
#     print(numero)
#     numero *= 2


comando = ""

# while comando.lower != "salir":
#     comando = input("Escribe un comando (escribe 'salir' para terminar): ")
#     print("Comando recibido:", comando)

while True:
    comando = input("Escribe un comando (escribe 'salir' para terminar): ")
    print("Comando recibido:", comando)
    if (comando.lower() == "salir"):
        break
