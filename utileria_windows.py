from tkinter import *
import os

def abrirCalculadora():
    os.system('calc')

def abrirVisual():
    os.system('code')

def salir():
    ventana.destroy()

ventana = Tk()
ventana.title('Utileria de windows')
ventana.geometry('450x250')

bCalc = Button(text='Calculadora', command=abrirCalculadora)
bCalc.place(x=50, y=50)
bvisual = Button(text='Visual Studio Code', command=abrirVisual)
bvisual.place(x=50, y=80)
bsalir  = Button(text='Salir', command=salir)
bsalir.place(x=50, y=110)
#agregar un botón más

ventana.mainloop()



