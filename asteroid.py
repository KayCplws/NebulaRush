import pygame
import random

class Asteroid:
    def __init__(self   , difficulty, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.inflate_ip(-20, -20)

        self.rect.x = random.randint(0, 760)
        self.rect.y = 0

        self.speed = random.randint(3, 6) + difficulty

    def update(self):
        self.rect.y += self.speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)
