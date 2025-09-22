saludo = 'Hola Global'


def saludar():
    global saludo
    saludo = 'Hola Local'


def saludarChanchito():
    saludo = 24
    print(saludo)


resultado1 = saludo + 3
print(resultado1)
saludar()
resultado2 = saludo + 3
print(saludo)
