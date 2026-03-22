import pygame

class Player:
    def __init__(self):
        self.rect = pygame.Rect(400, 500, 40, 40)
        self.speed = 5

    def handle_input(self, event):
        pass  # não usamos evento direto aqui

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 0), self.rect)