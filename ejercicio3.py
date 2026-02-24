"""
x = 10

if x < 15:
    print('x es menor que 15')
else :
    print('x es mayor que 15')

valores = [1, 2, 3, 4, 5]
if 6 in valores:
    print('El numero 5 esta entre los valores')
else:
    print('El numero 5 no esta entre los valores')


# CONDICIONALES 
#1. Dados dos números leídos por teclado, imprimir el mayor y si es par o impar.

num1 = int(input('Ingrese un número: '))
num2 = int(input('Ingrese un número: '))

if num1 > num2:
    print(f'{num1} es mayor que el numero {num2}')
    if num1 % 2 == 0:
        print ('y es par')
    else:
        print('es impar')
elif num1 < num2:
    print(f'{num2} es mayor a {num1}')
else:
    print('Ambos numeros son iguales')


#2. Escriba un programa para validar los datos de acceso ingresados por teclado por el usuario. 
# Los datos leídos son user y password. Se deben imprimir “acceso correcto” si los valores ingresados son
# “admin” y 12345 respectivamente. En cualquier otro caso “acceso denegado”.

user = input('Ingrese el usuario: ')
password = input('Ingrese la contraseña: ')

if user == "admin" and password == "12345":
    print("Acceso correcto")
else:
    print("Acceso denegado")

    #Ejercicios prácticos sobre bucles
#3. Escriba un programa que recibe las calificaciones de los alumnos de la materia de Programación Python e 
#imprime el promedio general.El programa se detiene cuando lee el número cero. Tenga en cuenta que se 
#desconoce cuantas calificaciones serán introducidas







#4. Modifique el programa anterior para que las calificaciones permitidas solo sean 1 al 5.



   
#5. Imprimir todos los números pares que existen entre dos números leídos por teclado usando bucles for.
num3 = int(input('Ingrese el numero inicial: '))
num4 = int(input('Ingrese el numero limite: '))
num5 = int(input('Ingrese el numero de salto: '))

print(f'Valores entre {num3} , {num4} es')
for x in range(num3+1, num4, num5):
    print(f'| {x} ', end=' ')
print('|', end='\n')

"""
#6. Imprimir un cuadrado y un triángulo con asteriscos o cualquier otra letra usando la estructura de repetición for()

#7. Desarrollar un programa que encuentre números primos. ¿Quién se lleva el premio de la sala?

numero = 10
while True:
    numero +=1
    es_primo = True
    for x in range(2,numero):
        if numero % x == 0:
            es_primo = False
    if es_primo:
        print(numero)

#8. Mejora el programa para que sea más eficiente y rápido a la hora de buscar números primos.
numero = 10000000
while True:
    numero +=1
    es_primo = True
    for x in range(2,int(numero/2)):
        if numero % x == 0:
            es_primo = False
            break
            
    if es_primo:
        print(numero)
