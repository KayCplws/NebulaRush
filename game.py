import pygame
import sys
from menu import Menu
from player import Player
from asteroid import Asteroid
from spawner import Spawner

class Game:
    def __init__(self):
        self.state = "menu"
        self.menu = Menu()

        self.player = Player()
        self.asteroids = []
        self.spawner = Spawner()

        self.score = 0
        self.font = pygame.font.SysFont(None, 30)

    def handle_input(self, event):
        if self.state == "menu":
            result = self.menu.handle_input(event)

            if result == "Jogar":
                self.state = "playing"

            elif result == "Sair":
                pygame.quit()
                sys.exit()

        elif self.state == "playing":
            self.player.handle_input(event)

    def update(self):
        if self.state == "playing":
            self.player.update()

            new_asteroid = self.spawner.spawn()
            if new_asteroid:
                self.asteroids.append(new_asteroid)

            for asteroid in self.asteroids:
                asteroid.update()

                if asteroid.rect.colliderect(self.player.rect):
                    self.state = "game_over"

            self.asteroids = [a for a in self.asteroids if a.rect.y < 600]

    def draw(self, screen):
        screen.fill((0, 0, 0))

        if self.state == "menu":
            self.menu.draw(screen)

        elif self.state == "playing":
            self.player.draw(screen)

            for asteroid in self.asteroids:
                asteroid.draw(screen)

        elif self.state == "game_over":
            text = self.font.render("GAME OVER - Pressione R", True, (255, 0, 0))
            screen.blit(text, (200, 300))
