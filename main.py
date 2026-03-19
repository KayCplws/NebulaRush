import pygame
import sys
from game import Game

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Nebula Rush')

game = Game()
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

