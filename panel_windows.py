import os 
import time

usuario = 'Evert Valdovino'

def esperar (texto):
    for x in range(6):
        os.system('cls')
        print(f'Cargando {texto} {x * 20} %')
        time.sleep(0.5)

while True:
    os.system('cls')
    print(f'Bienvenido {usuario}')
    print('Dashboard de Windows')
    op = input('1. Calc\n2. Paint\n3. Apagar\n4. No apagar\n0. Salir\nOpcion: ')
    if op == "1":
        esperar('Calculadora')
        os.system('calc')
    elif op =='2':
        esperar('Paint')
        os.system('mspaint')
    elif op == '3':
        esperar('El sistema se apagara en 5 minutos')
        os.system('shutdown -s -t 300')
    elif op == '4':
        esperar('Cancelar apagado')
        os.system('shutdown -a')
    elif op == '0':
        print(f'Adios {usuario}')
        break
    else:        
        print('Opción incorrecta')
        time.sleep(2)
