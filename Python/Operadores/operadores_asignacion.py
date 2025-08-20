print('*** Operadores de Asignación ***')
numero = 5
print(f'Valor de numero: {numero}')
numero = 10
print(f'Valor de numero: {numero}')
cadena = 'Saludos desde Python'
print(f'Valor de cadena: {cadena}')

# Asignación Múltiple
x, y, z = 5, 'Hola', -9.15
print(f'Valor de x: {x}, y = {y}, z = {z}')

# Asignación encadenada.
a = b = c = 10
print(f'Valor a = {a}, valor b = {b}, valor c = {c}')

# Intercambio de valores de una variable, sin utilizar variables temporales
x, y = 5, 10
print(f'Valor inicial de x = {x}, valor inicial de y = {y}')
# Aplicando el concepto de asignación múltiple, intercambiamos valores
x, y = y, x
print(f'Valor x = {x}, valor y = {y}')

# Recibir múltiples valores de la entrada del usuario
nombre,apellido = input('Ingresa tu nombre y apellido separados por coma: ').split(',')
print(f'Nombre: {nombre.strip()}')
print(f'Apellido: {apellido.strip()}')