import os, time, random

def lanzar_dados():
    return random.randrange(1,7)
 
while True:
    op = int(input('Elige un numero del 1 al 6: '))
    if op >= 1 and op <=6 :
        os.system('cls')
        print(f'Elegiste el numero: {op}')
        print('Lanzamos el dado')
        time.sleep(3)
        dado = lanzar_dados()
        print(f'Ha caido el dado {dado}')

        if dado == op:
            print('Buenas suerte haz ganado!!!')
            break
        else:   
            print('Haz perdido, vuelve a intentarlo!!!')
    else:
        print('Error de selecion de numero')
        print('Juego terminado')
        break
            