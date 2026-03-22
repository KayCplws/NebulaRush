import pygame
import sys
import os
import random

from menu import Menu
from player import Player
from spawner import Spawner

class Game:
    def __init__(self):
        self.state = "menu"
        self.menu = Menu()
        self.score = 0
        self.score_timer = 0
        self.hit_timer = 0
        self.lives = 4

        self.player = Player()
        self.asteroids = []
        self.spawner = Spawner()

        self.score = 0
        self.font = pygame.font.SysFont(None, 30)

        self.asteroid_images = []

        # BACKGROUND
        self.bg_menu = pygame.image.load("assets/background_menu.png").convert()
        self.bg_game = pygame.image.load("assets/background_play.png").convert()
        self.bg_gameover = pygame.image.load("assets/background_gameover.png").convert()

        # SCREEN SIZE
        self.bg_menu = pygame.transform.scale(self.bg_menu, (800, 600))
        self.bg_game = pygame.transform.scale(self.bg_game, (800, 600))
        self.bg_gameover = pygame.transform.scale(self.bg_gameover, (800, 600))

        # MUSIC


        path = "assets/Asteroid"

        for file in os.listdir(path):
            img = pygame.image.load(f"{path}/{file}").convert_alpha()
            img = pygame.transform.scale(img, (40, 40))
            self.asteroid_images.append(img)

        self.heart_img = pygame.image.load("assets/heart.png").convert_alpha()

    def handle_input(self, event):
        if self.state == "menu":
            result = self.menu.handle_input(event)

            if result == "Jogar":
                self.state = "playing"

            elif result == "Controles":
                self.state = "controls"

            elif result == "Sair":
                pygame.quit()
                sys.exit()

        elif self.state == "playing":
            self.player.handle_input(event)

        elif self.state == "game_over":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.__init__()

        elif self.state == "controls":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.state = "menu"

    def update(self):
        if self.state == "playing":
            self.player.update()
            self.score_timer += 1

            if self.score_timer >= 10:
                self.score += 1
                self.score_timer = 0
            difficulty = self.score // 200

            image = random.choice(self.asteroid_images)
            new_asteroid = self.spawner.spawn(difficulty, image)
            if new_asteroid:
                self.asteroids.append(new_asteroid)

            for asteroid in self.asteroids:
                asteroid.update()

                if self.player.rect.colliderect(asteroid.rect):
                    self.hit_timer = 10
                    self.lives -= 1
                    self.asteroids.remove(asteroid)

                    if self.lives <= 0:
                        pygame.time.delay(500)
                        self.state = "game_over"

            self.asteroids = [a for a in self.asteroids if a.rect.y < 600]

    def draw(self, screen):

        if self.hit_timer > 0:
            screen.fill((255, 0, 0))
            self.hit_timer -= 1
            return

        # BACKGROUNDS
        if self.state == "menu":
            screen.blit(self.bg_menu, (0, 0))

        elif self.state == "playing":
            screen.blit(self.bg_game, (0, 0))

        elif self.state == "game_over":
            screen.blit(self.bg_gameover, (0, 0))

        elif self.state == "controls":
            screen.blit(self.bg_menu, (0, 0))

        # STATES
        if self.state == "menu":
            self.menu.draw(screen)

        elif self.state == "playing":
            self.player.draw(screen)

            for i in range(self.lives):
                screen.blit(self.heart_img, (10 + i * 30, 40))

            for asteroid in self.asteroids:
                asteroid.draw(screen)

            score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
            screen.blit(score_text, (10, 10))

            for i in range(self.lives):
                pygame.draw.rect(screen, (255, 0, 0), (10 + i * 30, 40, 20, 20))

        elif self.state == "game_over":
            text = self.font.render("GAME OVER - Pressione R", True, (255, 0, 0))
            screen.blit(text, (200, 300))

            score_text = self.font.render(f'Score final: {self.score}', True, (255, 255, 255))
            screen.blit(score_text, (250,350))

        elif self.state == "controls":
            text1 = self.font.render("CONTROLES", True, (255, 255, 255))
            text2 = self.font.render("← → : mover nave", True, (255, 255, 255))
            text3 = self.font.render("R : reiniciar", True, (255, 255, 255))
            text4 = self.font.render("ESC : voltar", True, (255, 255, 255))

            screen.blit(text1, (300, 150))
            screen.blit(text2, (250, 250))
            screen.blit(text3, (250, 300))
            screen.blit(text4, (250, 350))
