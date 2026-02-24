from tkinter import Tk, Label, Entry, Button

# Crear ventana principal
ventana = Tk()
ventana.title("Ejemplo con botón")
ventana.geometry("450x250")

# Función que se ejecuta al presionar el botón
def saludar():
    nombre = entrada.get()
    etiqueta_resultado.config(text=f"Hola {nombre} 👋")

# Etiqueta
etiqueta = Label(ventana, text="Escribe tu nombre:")
etiqueta.pack()

# Campo de texto
entrada = Entry(ventana)
entrada.pack()

# Botón
boton = Button(ventana, text="Saludar", command=saludar)
boton.pack()

# Etiqueta para mostrar resultado
etiqueta_resultado = Label(ventana, text=" ")
etiqueta_resultado.pack()

# Mantener ventana abierta
ventana.mainloop()