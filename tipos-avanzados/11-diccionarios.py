punto = {"x": 10, "y": 20}
print(punto)
print(punto["x"])  # Accede al valor asociado a la clave "x"

punto["z"] = 30  # Agrega una nueva clave "z" con su valor

if "y" in punto:  # Verifica si la clave "y" existe
    print("La clave 'y' está en el diccionario punto")

print(punto.get("x"))  # Obtiene el valor de la clave "x"

# Intenta obtener la clave "a", devuelve "No existe" si no está presente
print(punto.get("a", "No existe"))
print(punto.get("y"))  # Obtiene el valor de la clave "y"

del punto["x"]  # Elimina la clave "x" del diccionario

del (punto["y"])  # Elimina la clave "y" del diccionario

punto["x"] = 10  # Vuelve a agregar la clave "x" con su valor

for valor in punto:
    print(valor, punto[valor])  # Imprime cada clave y su valor asociado

for valor in punto.items():  # Itera sobre las claves y valores del diccionario
    print(valor)  # Imprime cada par clave-valor como tupla

for llave, valor in punto.items():  # Itera sobre las claves y valores del diccionario
    print(llave, valor)  # Imprime cada par clave-valor

usuarios = [
    {"id": "1", "nombre": "Juan", "edad": 30},
    {"id": "2", "nombre": "Ana", "edad": 25},
    {"id": "3", "nombre": "Luis", "edad": 28}
]

for usuario in usuarios:
    print(usuario["nombre"])  # Imprime el nombre de cada usuario
