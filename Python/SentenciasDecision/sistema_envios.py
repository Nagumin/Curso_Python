print('*** Sistema de Envios ***')

# Definimos las tarifas de envío por kilogramo

TARIFA_NACIONAL = 10
TARIFA_INTERNACIONAL = 20

# Solicitamos los valores de destino y peso al usuario
destino = input('Destino (Nacional/Internacional): ')
peso = float(input('Peso del paquete (kg): '))

# Cálculo del envío del paquete
costo_envio = None
destino = destino.strip().lower()
if destino == 'nacional':
    costo_envio = peso * TARIFA_NACIONAL
elif destino == 'internacional':
    costo_envio = peso * TARIFA_INTERNACIONAL
else:
    print('Destino no válido. Ingresa el valor de nacional o internacional.')

# Mostramos el costo de envío sólo si es un valor válido
if costo_envio is not None:
    print(f'El costo de envío del paquete es: ${costo_envio:.2f}')