import pygame
import sys
import random
from nave import NaveJugador
from enemigo import Enemigo
from explosion import Explosion

#Detecta la colision
def hay_colision(enemigo, bala):
    enemigo_rect = pygame.Rect (enemigo.x, enemigo.y, enemigo.image.get_width(), enemigo.image.get_height())
    return enemigo_rect.colliderect (bala.rect)

# Detecta la colision
def hay_colision_nave(enemigo, nave):
    """Detectar colision usando rectangulos de Pygame"""
    enemigo_rect = pygame.Rect(enemigo.x, enemigo.y, enemigo.image.get_width(), enemigo.image.get_height())
    nave_rect = pygame.Rect(nave.x, nave.y, nave.image.get_width(), nave.image.get_height())
    return enemigo_rect.colliderect(nave_rect)


def mostrar_game_over(pantalla, fuente_grande):
    pantalla.fill((0, 0, 0)) # Limpiamos la pantalla

    texto = fuente_grande.render(" GAME OVER ", True, (255, 0, 0))
    rect = texto.get_rect(center=(ANCHO // 2, ALTO // 2 - 20))
    pantalla.blit(texto, rect)

    texto2 = fuente_grande.render(" Presione ENTER para salir ", True, (200, 200, 200))
    rect = texto2.get_rect(center=(ANCHO // 2, ALTO // 2 + 50))
    pantalla.blit(texto2, rect)

    pygame.display.flip()

    #Esperar que el usuario presione ENTER
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                pygame.quit()
                sys.exit()

# Constante de pantalla
ANCHO = 800
ALTO = 600
VEL_NAVE = 5
puntaje = 0
vidas = 3

# Inicialización del Pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("assets/sound/fondo.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.3)
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Space Invaders - Fase 5")
clock = pygame.time.Clock()
COLOR = (0, 0, 0)
fuente = pygame.font.SysFont("Arial", 28) #Fuente para mostar el Score/puntaje
fuente_grande = pygame.font.SysFont("Arial", 60, bold=True)
#hasta aca zona de inicializacion
# Creamos la nave dedl jugador, centrada abajo
nave = NaveJugador(
    image_path= "assets/images/nave1.png",
    x_inicial = ANCHO // 2  - 25, # Centrada (50 px de ancho)
    y_inicial = ALTO - 60, # cerca del borde inferior
    velocidad = VEL_NAVE,
    limite_izq = 0,
    limite_der = ANCHO - 50
)

# Explosiones
explosiones = []

# Crear Enemigos
enemigos = []
for i in range(6):
    enemigo = Enemigo("assets/images/ovni.png", ANCHO, ALTO)
    enemigos.append(enemigo)

# Cargar el sonido (una sola vez, fuera del bucle)
sonido_explosion = pygame.mixer.Sound("assets/sound/colision.mp3")

# Game Loop
while True:
    #Manejo de enventos (teclado, cerrar ventana, etc.)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Evento de disparo
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                nave.disparar()

    # Dibujar (reubicar personajes)
    pantalla.fill(COLOR) # Fondo
    # Lógica del juego (por ahora nada)
    nave.update()
    nave.dibujar(pantalla) # Nave

    for enemigo in enemigos:
        enemigo.movimiento()

        # Nueva deteccion de colisión con colliderect
        for bala in nave.balas:
            if hay_colision(enemigo, bala):
                sonido_explosion.play()
                explosion = Explosion(enemigo.x, enemigo.y)
                explosiones.append(explosion)
                puntaje += 1
                enemigo.x = random.randint(0, ANCHO - 64)
                enemigo.y = random.randint(50, 150)
                if puntaje % 5 == 0:
                    for enemigo in enemigos:
                        enemigo.x_velocidad *= 1.5
                nave.balas.remove(bala)

        if hay_colision_nave(enemigo, nave):
            vidas -= 1
            enemigo.x = random.randint(0, ANCHO - 64)
            enemigo.y = random.randint(50, 150)
            sonido_explosion.play()

            # Reposicionar la nave
            nave.x = ANCHO // 2 - 25
            nave.y = ALTO - 60
            nave.dibujar(pantalla)
        
        # Si no quedan mas vida --> GAME OVER
        if vidas <= 0:
            mostrar_game_over(pantalla, fuente_grande)

        enemigo.dibujar(pantalla) # Enemigo

        for explosion in explosiones:
            explosion.dibujar(pantalla)
            explosion.update()
            if explosion.termino():
                explosiones.remove(explosion)
    # # Dibujar
    # pantalla.fill(COLOR) # Pantalla
    # nave.dibujar(pantalla) # Nave
    # unEnemigo.dibujar(pantalla) #Enemigo
    texto_puntaje = fuente.render(f"Score: {puntaje}", True, (255, 255, 255))
    texto_vidas = fuente.render(f"Vidas: {vidas}", True, (255,100, 100))
    pantalla.blit(texto_vidas, (10, 45))
    pantalla.blit(texto_puntaje, (10, 10))
    #Actualizar la pantalla    
    pygame.display.flip()
    clock.tick(60)