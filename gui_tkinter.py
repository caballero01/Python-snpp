from tkinter import *
from tkinter import ttk

def saludar():
    resultado.config(text='Saldo actual: 16.500')

ventana = Tk()
ventana.title('LOGIN')
ventana.geometry('450x250')

frm = ttk.Frame(ventana, padding=10)
frm.grid()
ttk.Label(frm, text='Presiona el botón para ver el saldo').grid(column= 0, row= 0)
ttk.Button(frm, text= 'Ver saldo', command=saludar).grid(column=0, row=1)

# Label vacío que se actualizará
resultado = ttk.Label(frm, text='')
resultado.grid(column=0, row=2)

ventana.mainloop()

#----------------------------------

import tkinter as tk
from tkinter import ttk

def main():
    ventana = tk.Tk()
    ventana.title("LOGIN")
    ventana.geometry("450x250")
    ventana.resizable(False, False)

    saldo_var = tk.StringVar()

    def mostrar_saldo():
        saldo_var.set("Saldo actual: 16.500")

    frm = ttk.Frame(ventana, padding=20)
    frm.grid(sticky="nsew")

    ventana.columnconfigure(0, weight=1)
    ventana.rowconfigure(0, weight=1)

    ttk.Label(frm, text="Presiona el botón para ver el saldo").grid(column=0, row=0, pady=10)

    ttk.Button(frm, text="Ver saldo", command=mostrar_saldo).grid(column=0, row=1, pady=10)

    ttk.Label(frm, textvariable=saldo_var).grid(column=0, row=2, pady=10)

    ventana.mainloop()

if __name__ == "__main__":
    main()
