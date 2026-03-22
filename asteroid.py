import pygame
import random

class Asteroid:
    def __init__(self   , difficulty):
        self.rect = pygame.Rect(random.randint(0, 760), 0, 40, 40)
        self.speed = random.randint(3, 6) + difficulty

    def update(self):
        self.rect.y += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)
