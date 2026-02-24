'''
nombre1 = input('Ingrese su nombre: ')
print('Hola' + nombre1)

nombre = 'Evert Valdovino'
edad = '22'
ciudad = 'Fernando de la Mora'
print('Bienvenido al curso de Python:',nombre, 'con',edad,'años de edad, de la ciudad',ciudad )

dividendo = int(input('Ingrese numero dividendo: '))
divisor = int(input('Ingrese numero divisor: '))
if divisor != 0:
    resultado = dividendo/divisor
else:
    resultado = 'División por cero_Indeterminado'
print('El resultado es' + str(resultado))

tp = 23
print('El dato ingresado es un tipo de Dato', type(tp))

tp1 = True
print('El dato ingresado es un tipo de Dato', type(tp1))

tp2 = 'SNPP'
print('El dato ingresado es un tipo de Dato', type(tp))

edad1 = -0.4555
print('El dato ingresado es un tipo de Dato', type(edad1))

'''
#lee un texto y lo almacena
nombre = input('¿Cual es tu nombre?: ')
print(f'Un gusto conocerte humano desconocido llamado: {nombre}')

print(f'Vaya tu nombre tiene {len(nombre)}, letras!')

curso = 'Bienvenido al curso de Python'
print(curso)

acceso  = True
print(f'el acceso es igual a {acceso}')