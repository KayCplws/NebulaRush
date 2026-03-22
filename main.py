import pygame
import sys
from game import Game

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Nebula Rush")

clock = pygame.time.Clock()
game = Game()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        game.handle_input(event)

    game.update()
    game.draw(screen)

    pygame.display.flip()
    clock.tick(60)
