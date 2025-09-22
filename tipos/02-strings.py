nombre_curso = "Ultimate Python"
descripcion = """
Ultimate Python,

este curso contempla todos los detalles que necesitas aprender para encontrar un trabajo como programador
"""
print(len(nombre_curso))  # Longitud de la cadena

print(nombre_curso[0])  # Primer caracter

# Subcadena desde el índice 0 hasta el 6 (sin incluir el 7)
print(nombre_curso[0:8])

print(nombre_curso[9:])  # Desde el índice 9 hasta el final

print(nombre_curso[:8])  # Desde el inicio hasta el índice 8 (sin incluir el 9)

print(nombre_curso[:])  # Imprime toda la cadena
