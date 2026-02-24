print('La suma de 3 + 4 es: ', 3 + 4)
print('La resta de 10 - 4 es: ', 10-4)
print('La multipliación de 20 * 5 es: ', 20*5)
print('La división de 10/7 es: ', 10/7)
print('La  de 10 // 4 es: ', 10 // 4)
print('La suma de 10**4 es: ', 10**4)


a = 2
b = -7
c = 3
x1 = int((-b + (b**2 - 4*a*c)**0.5) / (2*a))
x2 = int((-b - (b**2 - 4*a*c)**0.5) / (2*a))
print('La ecuación de X1 es: ', x1)
print('La ecuación de x2 es: ', x2)


x = 2
print('La ecuación de x es: ', int((2*(x**2) - (7*x) + 3)))

print('SNPP ' + 'CTFPPP ' + 'PROGRAMACIÓN PYTHON')
print('Aula', str(222))

print(3 > 4 )
print(3 < 4 )
print(3 >= 4 )
print(3 <= 4 )
print(3 == 4 )
print(3 != 4 )
 
 #Ejercicio 4
nombre = 'Evert'
apellido = 'Evaristo'

print('Mi nombre es ' +nombre+ ' y mi segundo nombre es ' +apellido)

texto = 'Este texto \n tiene salto de línea y \t tabulación'
print(texto)

# Formateo

user, password, email = 'evert', 123, 'evertvaldovino523@gmail.com'

print('Su usuario y contraseña es {} {} y su email {}' .format(user, password, email))
print('Su usuario y contraseña es %s %d y su email %s' % (user, password, email))
print('Su usuario y contraseña es ' + user + ' ' + str(password) + ' y su email ' + email)
print(f'Su usuario y contraseña es {user} {password} y su email {email}')
print('su datos de usuario es: {} contraseña: {} y su email: {}' .format(user, password, email))