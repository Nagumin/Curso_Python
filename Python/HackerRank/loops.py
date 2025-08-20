while True:
    try:
        n = int(input("Ingresa un numero entero positivo: "))
        if n < 1:
            print("Debe ser mayor que cero. Intenta de nuevo")
            continue
        break #Salimos del bucle si es correcto
    except ValueError:
        print("Eso no es un número entero válido. Intenta de nuevo")

# Mostrar los cuadrados desde 1 hasta n
for i in range(n):
    print(i*i)
