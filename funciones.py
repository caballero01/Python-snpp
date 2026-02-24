#Lista
calificaciones = [1,2,3,3.5,5]
nombres = ['moises', 'evert', 'luis', 'mabel', 'marle']
listas_variadas = ['Moises', 123, True, 10.5, [0,1,3]]
print("Estudiante:",nombres[0], "calificación:",calificaciones[3])

nombres.append('Anibal')
print(nombres)

nombres.remove('luis')
print(nombres)

#Ejercicios listas, tuplas y diccionarios
#1. Crear una aplicación que utilice funciones para cargar una lista y otra para imprimir el contenido.
lista = []
def cargar_lista():
    v = input('Ingrese un valor: ')
    lista.append(v)
    print(f'El valor insertado es: {v}')
def imprimir_lista():
    print('Elementos de la lista')
    print(lista)
while True:
    print('Gestionar lista')
    opcion = input('1.Cargar\n2.Imprimir\n0.Salir\nElige: ')
    if (opcion == '1'):
        cargar_lista()
    elif(opcion == '2'):
        imprimir_lista()
    elif (opcion == '0'):
        print('Adios')
        break
    else:
        print('No entiendo esa orden')

#Dict (DICCIONARIO)

producto = {'manzana': 2300, 'pera': 4500, 'sandia': 30000}

print(f'Precio de la manzana es Gs {producto['manzana']}, de la pera es Gs:{producto["pera"]}, y de la sandia es Gs:{producto["sandia"]}')
print('Precios', producto)


#FUNCIONES 
