import pyttsx3

motor = pyttsx3.init()
texto = 'Hola mundo, te leo un cuento.'
motor.say(texto)
motor.runAndWait()
