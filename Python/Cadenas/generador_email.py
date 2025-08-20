print('*** Generador de Email ***')

nombre_usuario = ' Manuel Perilla '
print(f'Nombre de usuario:{nombre_usuario}')
nombre_formateado = nombre_usuario.strip().lower().replace(' ','.')
print(f'Nombre usuario normalizado: {nombre_formateado}')

nombre_empresa = 'Alphabet Inc'
print(f'\nNombre empresa: {nombre_empresa}')
extension_dominio = '.com'
print(f'Extension dominio: {extension_dominio}')
dom_email_norm = '@' + nombre_empresa.lower().replace(' ','') + extension_dominio
print(f'Dominio de email normalizado: {dom_email_norm}')

email = nombre_formateado + dom_email_norm
print(f'\nEmail final generado: {email}')