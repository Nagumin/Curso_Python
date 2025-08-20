print('\n*** Sistema de Reserva de Hotel ***\n')

# Entrada de datos
nombre_cliente = input('Nombre Cliente: ')
estadia = int(input('Ingrese la cantidad de días a reservar: '))
vista_al_mar = input('Su habitación tiene vista al mar? (Sí/No): ')

# Normalización de la respuesta
vista_normalizada = vista_al_mar.strip().lower().replace("í", "i")

# Constantes
TARIFA_BASE_DIA = 300000
COSTO_VISTA_MAR = 159900

# Cálculo de cargo total
recargo = COSTO_VISTA_MAR * estadia if vista_normalizada == 'si' else 0
cargo_total = TARIFA_BASE_DIA * estadia + recargo

# Preparar texto legible para la vista al mar
vista_mensaje = 'Sí' if vista_normalizada == 'si' else 'No'

# Mostrar resultados
print('\n--------- Detalles de Reserva de Hotel ----------')
print(f'Nombre Cliente: {nombre_cliente}')
print(f'Días de estadía: {estadia}')
print(f'Cargo total: ${cargo_total:,.2f}')
print(f'Habitación con vista al mar: {vista_mensaje}')