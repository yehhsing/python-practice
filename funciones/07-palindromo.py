def es_palindromo(palabra):
    """
    Verifica si una palabra es un palíndromo.

    Un palíndromo es una palabra que se lee igual de izquierda a derecha que de derecha a izquierda.

    Args:
        palabra (str): La palabra a verificar.

    Returns:
        bool: True si la palabra es un palíndromo, False en caso contrario.
    """
    # Convertir la palabra a minúsculas y eliminar espacios
    palabra = palabra.strip().lower()
    palabra_reversa = ''
    # Revertir la palabra
    for letra in palabra:
        palabra_reversa = letra + palabra_reversa

    # Comparar la palabra con su reverso (forma mas eficiente)
    # return palabra == palabra[::-1]
    return palabra == palabra_reversa


# Ejemplo de uso
print('Abba', es_palindromo('Abba'))  # True
print('Python', es_palindromo('Python'))  # False

TestPalabra = "Anita lava la tina"
if es_palindromo(TestPalabra):
    print(f'"{TestPalabra}" es un palíndromo.')
else:
    print(f'"{TestPalabra}" no es un palíndromo.')
