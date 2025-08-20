print('*** Cálculo Área y Perimetro de un Rectángulo ***')

base = float(input('Ingresa la base del rectángulo: '))
altura = float(input('Ingresa la altura del rectángulo: '))

# Realizar los cálculos
area = base * altura
perimetro = 2 * (base + altura)

print(f'El área del rectángulo es: {area} unidades cuadradas')
print(f'El perimetro del rectángulo es: {perimetro} unidades')