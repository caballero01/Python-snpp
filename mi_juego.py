import pygame
import random
import sys
import os
import math
import array

pygame.init()
pygame.mixer.init(frequency=44100, size=-16, channels=1)

# ==============================
# CONFIGURACIÓN
# ==============================

ANCHO = 800
ALTO = 600
TAM = 20
FPS_BASE = 10
ARCHIVO_RECORD = "record.txt"

NEGRO = (20, 20, 20)
BLANCO = (255, 255, 255)
ROJO = (220, 50, 50)
AMARILLO = (255, 200, 0)

SKINS = [
    (0, 200, 0),
    (0, 150, 255),
    (255, 100, 0),
    (200, 0, 200),
]

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Viborita PRO 🐍")
reloj = pygame.time.Clock()

fuente_grande = pygame.font.SysFont("consolas", 50)
fuente = pygame.font.SysFont("consolas", 25)

# ==============================
# GENERADOR DE SONIDOS
# ==============================

def generar_tono(frecuencia=440, duracion=0.2):
    sample_rate = 44100
    n_samples = int(sample_rate * duracion)
    buf = array.array("h")

    for s in range(n_samples):
        t = float(s) / sample_rate
        val = int(32767 * 0.5 * math.sin(2 * math.pi * frecuencia * t))
        buf.append(val)

    return pygame.mixer.Sound(buffer=buf)

sonido_comer = generar_tono(880, 0.1)
sonido_perder = generar_tono(220, 0.4)

# ==============================
# RECORD
# ==============================

def cargar_record():
    if not os.path.exists(ARCHIVO_RECORD):
        return 0
    with open(ARCHIVO_RECORD, "r") as f:
        return int(f.read())

def guardar_record(puntaje):
    with open(ARCHIVO_RECORD, "w") as f:
        f.write(str(puntaje))

# ==============================
# MENÚ PRINCIPAL
# ==============================

def menu():
    skin_index = 0

    while True:
        pantalla.fill(NEGRO)

        titulo = fuente_grande.render("VIBORITA PRO", True, BLANCO)
        pantalla.blit(titulo, (ANCHO//2 - 200, 120))

        jugar = fuente.render("ENTER - Jugar", True, BLANCO)
        skin = fuente.render("S - Cambiar Skin", True, BLANCO)
        salir = fuente.render("Q - Salir", True, BLANCO)

        pantalla.blit(jugar, (ANCHO//2 - 120, 250))
        pantalla.blit(skin, (ANCHO//2 - 150, 300))
        pantalla.blit(salir, (ANCHO//2 - 90, 350))

        pygame.draw.rect(pantalla, SKINS[skin_index],
                         (ANCHO//2 - 50, 420, 100, 30), border_radius=8)

        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    juego(SKINS[skin_index])
                if evento.key == pygame.K_s:
                    skin_index = (skin_index + 1) % len(SKINS)
                if evento.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# ==============================
# JUEGO PRINCIPAL
# ==============================

def juego(color_vibora):

    x = ANCHO // 2
    y = ALTO // 2
    dx = 0
    dy = 0

    vibora = []
    longitud = 1
    velocidad = FPS_BASE

    comida_x = random.randrange(0, ANCHO - TAM, TAM)
    comida_y = random.randrange(0, ALTO - TAM, TAM)

    record = cargar_record()

    corriendo = True

    while corriendo:

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT and dx == 0:
                    dx = -TAM; dy = 0
                elif evento.key == pygame.K_RIGHT and dx == 0:
                    dx = TAM; dy = 0
                elif evento.key == pygame.K_UP and dy == 0:
                    dx = 0; dy = -TAM
                elif evento.key == pygame.K_DOWN and dy == 0:
                    dx = 0; dy = TAM

        x += dx
        y += dy

        # Colisión bordes
        if x < 0 or x >= ANCHO or y < 0 or y >= ALTO:
            sonido_perder.play()
            break

        pantalla.fill(NEGRO)

        # Efecto visual comida (pulso)
        pulso = 5 * math.sin(pygame.time.get_ticks() * 0.01)
        pygame.draw.rect(pantalla, AMARILLO,
                         (comida_x, comida_y,
                          TAM + pulso, TAM + pulso),
                         border_radius=5)

        cabeza = [x, y]
        vibora.append(cabeza)

        if len(vibora) > longitud:
            del vibora[0]

        # Colisión consigo misma
        for bloque in vibora[:-1]:
            if bloque == cabeza:
                sonido_perder.play()
                corriendo = False

        # Dibujar vibora con efecto glow simple
        for bloque in vibora:
            pygame.draw.rect(pantalla, color_vibora,
                             (bloque[0], bloque[1], TAM, TAM),
                             border_radius=6)

        # Comer
        if x == comida_x and y == comida_y:
            sonido_comer.play()
            comida_x = random.randrange(0, ANCHO - TAM, TAM)
            comida_y = random.randrange(0, ALTO - TAM, TAM)
            longitud += 1
            velocidad += 0.5   # 🚀 aumento progresivo

        # UI
        puntaje_txt = fuente.render(f"Puntaje: {longitud-1}", True, BLANCO)
        record_txt = fuente.render(f"Record: {record}", True, BLANCO)

        pantalla.blit(puntaje_txt, (10, 10))
        pantalla.blit(record_txt, (10, 40))

        pygame.display.update()
        reloj.tick(velocidad)

    # Guardar récord
    if longitud-1 > record:
        guardar_record(longitud-1)

    pantalla.fill(NEGRO)
    game_over = fuente_grande.render("GAME OVER", True, ROJO)
    pantalla.blit(game_over, (ANCHO//2 - 170, ALTO//2 - 40))
    pygame.display.update()
    pygame.time.wait(2000)

# ==============================
# EJECUCIÓN
# ==============================

if __name__ == "__main__":
    menu()
