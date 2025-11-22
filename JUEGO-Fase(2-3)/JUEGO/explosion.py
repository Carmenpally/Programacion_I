import pygame

class Explosion:
    def __init__(self, x, y, duracion=15):
        self.x = x
        self.y = y
        self.duracion = duracion
        self.frame = 0
        #Si utilizamos un sprite de exolsion
        # self.imagen = pygame.image.load("assets/exolusion.png")
        #self.imagen = pugame.transform.scale(self.imagen, (40, 40))

    def update(self):
        self.frame += 1

    def dibujar(self, surface):
        # Si no usamos imagen (explosion simple con circulos )
        pygame.draw.circle(surface, (255, 100, 0), (self.x, self.y), 30)
        pygame.draw.circle(surface, (255, 100, 0), (self.x, self.y), 20)

    def termino(self):
        return self.frame >= self.duracion