import sys
from menu import Menu
import pygame

class Game:
    def __init__(self):
        self.state = 'menu'
        self.menu = Menu()

    def handle_input(self, event):
        if self.state == 'menu':
            result = self.menu.handle_input(event)

            if result == 'Jogar':
                self.state = 'playing'

            elif result == 'Sair':
                pygame.quit()
                sys.exit()

    def drawn(self, screen):
        if self.state == 'menu':
            self.menu.draw(screen)
