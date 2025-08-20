print('*** El mayor de dos números ***')

# Pedir primer número con validación
while True:
    entrada_uno = input('Ingrese el primer número entero: ')
    if entrada_uno.strip().isdigit() or (entrada_uno.strip().startswith('-') and entrada_uno.strip()[1:].isdigit()):
        numero_uno = int(entrada_uno)
        break
    else:
        print("🚫 Eso no es un número entero válido. Intente de nuevo.")

# Pedir segundo número con validación
while True:
    entrada_dos = input('Ingrese el segundo número entero: ')
    if entrada_dos.strip().isdigit() or (entrada_dos.strip().startswith('-') and entrada_dos.strip()[1:].isdigit()):
        numero_dos = int(entrada_dos)
        break
    else:
        print("🚫 Eso no es un número entero válido. Intente de nuevo.")

if numero_uno == numero_dos:
    print(f'\nEl número {numero_uno} es igual al número {numero_dos}')
elif numero_uno > numero_dos:
    print(f'El número {numero_uno} es mayor que el número {numero_dos}')
else:
    print(f'El número {numero_dos} es mayor que el número {numero_uno}')