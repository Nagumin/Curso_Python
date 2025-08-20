print('*** Sistema de Autenticación ***')

USUARIO_VALIDO = 'admin'
PASSWORD_VALIDO = '123'

usuario = input('Ingresa tu usuario: ')
password = input('Ingresa tu password: ')

if usuario == USUARIO_VALIDO and password == PASSWORD_VALIDO:
    print('Bienvenido al Sistema')
elif usuario == USUARIO_VALIDO:
    print('Password incorrecto, por favor corregirlo!')
elif password == PASSWORD_VALIDO:
    print('Usuario incorrecto, por favor corregirlo!')
else:
    print('Usuario y password incorrectos, por favor corregirlos!')