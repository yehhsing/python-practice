"""Calculadora simple en Python."""
print("Bienvenido a la calculadora simple\nPara salir, escribe 'salir'\nlas operaciones disponibles son: suma, resta, mult, div")

numero_base = ""
while True:
    if not numero_base:
        numero_base = input("Introduce un número base: ")
        if numero_base.lower() == "salir":
            break
    operacion = input("Introduce la operación (suma, resta, mult, div): ")
    if operacion.lower() == "salir":
        break
    numero_siguiente = input("Introduce el siguiente número: ")
    if numero_siguiente.lower() == "salir":
        break
    try:
        numero_base = float(numero_base)
        numero_siguiente = float(numero_siguiente)
        if operacion.lower() == "suma":
            numero_base += numero_siguiente
        elif operacion.lower() == "resta":
            numero_base -= numero_siguiente
        elif operacion.lower() == "mult":
            numero_base *= numero_siguiente
        elif operacion.lower() == "div":
            if numero_siguiente == 0:
                print("Error: División por cero no permitida.")
                continue
            numero_base /= numero_siguiente
        else:
            print("Operación no reconocida. Inténtalo de nuevo.")
            continue
        print(f"Resultado actual: {numero_base}")
    except ValueError:
        print("Error: Entrada no válida. Asegúrate de introducir números válidos.")

    # if (input_usuario.lower() == "salir"):
    #     break
