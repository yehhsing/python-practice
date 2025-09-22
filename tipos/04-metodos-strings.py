animal = " chanCHito feliz "

print(animal.upper())  # Convierte a mayúsculas
print(animal.lower())  # Convierte a minúsculas

# Capitaliza la primera letra (asegurar que no tenga espacios al inicio y al final)
print(animal.strip().capitalize())

print(animal.title())  # Capitaliza la primera letra de cada palabra
print(animal.strip())  # Elimina espacios al inicio y al final
print(animal.lstrip())  # Elimina espacios al inicio
print(animal.rstrip())  # Elimina espacios al final

print(animal.find("CH"))  # Encuentra la posición de la subcadena "CH"
print(animal.find("Ch"))
print(animal.replace("nCH", "j"))

print("nCH" in animal)  # Verifica si "nCH" está en la cadena
print("nCH" not in animal)  # Verifica si "nCH" no está en la cadena
