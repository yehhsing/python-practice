from collections import deque

fila = deque([1, 2])
fila.append(3)  # Agrega un elemento al final de la fila
fila.append(4)  # Agrega otro elemento al final de la fila
print(fila)  # Imprime la fila actual: deque([1, 2, 3, 4])
fila.popleft()  # Elimina el primer elemento de la fila
fila.popleft()  # Elimina el primer elemento de la fila
if not fila:  # Verifica si la fila está vacía
    print("La fila está vacía")  # Imprime si la fila está vacía


lista = [1, 2, 3, 4]
