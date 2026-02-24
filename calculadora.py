class calculadora:
    #atributos
    numero1 = None
    numero2 = None
    resultado = None
    historial = []

    #Constructor
    def __init__(self):
        self.numero1 = 0
        self.numero2 = 0
        self.resultado = 0
        self.historial.append('Iniciando....')

    #metodos
    def cargar(self, x, y):
        self.numero1 = x
        self.numero2 = y

    def sumar (self):
        resultado =  self.numero1 + self.numero2
        return resultado

if __name__ == "__main__":
    #Instanciar el objeto
    casio = calculadora()

    casio.cargar(12,3)
    
    print(f'La suma de {casio.numero1} y {casio.numero2} es {casio.sumar()}')