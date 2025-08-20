print('*** Calculadora en Python ***')

operando1 = operando2 = resultado = 0
salir = False
while not salir:
    print(f'''Operaciones que puedes realizar:
    1. Suma
    2. Resta
    3. Multiplicación
    4. Division
    5. Salir''')
    opcion = int(input('Escoge una opción: '))
    # Vamos a solicitar el valor de los operandos
    if 1 <= opcion <= 4:
        operando1 = float(input('Dame el valor 1: '))
        operando2 = float(input('Dame el valor 2: '))
    # Revisamos el tipo de operación a realizar
    if opcion == 1: # Suma
        resultado = operando1 + operando2
        print(f'El resultado de la suma es: {resultado:.2f}\n')
    elif opcion == 2: # Resta
        resultado = operando1 - operando2
        print(f'El resultado de la resta es: {resultado:.2f}\n')
    elif opcion == 3: # Multiplicación
        resultado = operando1 * operando2
        print(f'El resultado de la multiplicacion es: {resultado:.2f}\n')
    elif opcion == 4: # División
        resultado = operando1 / operando2
        print(f'El resultado de la division es: {resultado:.2f}\n')
    elif opcion == 5:
        print(f'Saliendo del programa de Calculadora. Hasta pronto!')
        salir = True
    else:
        print(f'Opción inválida, selecciona otra opción... \n')