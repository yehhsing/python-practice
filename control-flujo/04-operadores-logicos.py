# and, or , not
# and es cuando ambas condiciones son verdaderas
# or es cuando al menos una condición es verdadera
# not es para negar una condición

gas = False
encendido = True
edad = 18

if not gas and (encendido or edad >= 18):
    print("El auto está en marcha")
