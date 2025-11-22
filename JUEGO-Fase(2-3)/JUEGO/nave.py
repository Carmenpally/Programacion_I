import pygame
from bala import Bala

COLOR_NAVE = (0, 255, 0) # Verde para verla facil
ANCHO_NAVE = 50
ALTO_NAVE = 50

class NaveJugador:
    # COMO NACE EL OBJETO
    def __init__(self, image_path, x_inicial, y_inicial, velocidad, limite_izq, limite_der):
        # Estado interno (atributos)
        self.image = pygame.image.load(image_path) 
        self.x = x_inicial
        self.y = y_inicial
        self.velocidad = velocidad
        self.limite_izq = limite_izq
        self.limite_der = limite_der
        # Rectangulo para representar la nave
        # self.rect = pygame.Rect(self.x, self.y, ANCHO_NAVE, ALTO_NAVE)
        self.balas = [] #lista para almacenar balas activas

    def manejar_input(self):
        """Lee el teclado y ajustar la posicion de la nave"""
        teclas = pygame.key.get_pressed()

        if teclas [pygame.K_LEFT]:
            self.x -= self.velocidad
        if teclas[pygame.K_RIGHT]:
            self.x += self.velocidad


            #Disparo
            # pygame.key.get.pressed() no detecta la tecla recien presionada
            # asi que lo manejaremos desde el loop principal

        # Limites de pantalla (no salirse)
        if self.x < self.limite_izq:
            self.x = self.limite_izq
        if self.x > self.limite_der:
            self.x = self.limite_der

        # Actualizo el rect para que siga en x, y
        # self.rect.topleft = (self.x, self.y)
# surface -->seria como la pantalla, para indicar donde lo va a dibujar // DIBUJAR LA FIGURA DESPUES DEL UPDATE
    def dibujar (self, surface):
        """Dibuja la nave como un rectangulo"""
        # pygame.draw.rect(surface, COLOR_NAVE, self.rect)
        # Mas adelante esto será una imagen y no un cuadrado
        surface.blit(self.image, (self.x, self.y))
        # bala = " "
        for bala in self.balas:
            bala.dibujar(surface)


    # SE EJECUTA EN CADA FRAME
    def update(self):
        """Punto central de actualizacion"""
        self.manejar_input()
        # Más comportamientos  a futuro: disparar, animaciones, etc.

        # Actualizar y limpiar balas
        for bala in self.balas[:]:
            bala.update()
            if bala.fuera_de_pantalla():
                self.balas.remove(bala)


    def disparar(self):
        """Crear una nueva bala desde el centro superior de la nave"""
        x_bala = self.x + ANCHO_NAVE // 2 - 2
        y_bala = self.y 
        nueva_bala = Bala(x_bala, y_bala, velocidad=8)
        self.balas.append(nueva_bala)
