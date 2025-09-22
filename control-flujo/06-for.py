buscar = 10
for numero in range(5):
    print("Número actual:", numero)
    if numero == buscar:
        print("Encontré el número", buscar)
        break

    # print(numero, numero * 'hola mundo ')
else:
    print("No encontré el número", buscar)
