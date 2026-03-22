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

        self.player = Player()
        self.asteroids = []
        self.spawner = Spawner()

        self.score = 0
        self.score_timer = 0
        self.hit_timer = 0
        self.lives = 4

        self.font = pygame.font.Font("assets/fonts/paul-font/Paul-le1V.ttf", 20)

        # BACKGROUNDS
        self.bg_game = pygame.image.load("assets/background_play.png").convert()
        self.bg_gameover = pygame.image.load("assets/background_gameover.png").convert()

        self.bg_game = pygame.transform.scale(self.bg_game, (800, 600))
        self.bg_gameover = pygame.transform.scale(self.bg_gameover, (800, 600))

        # MÚSICAS
        self.music_game = "assets/level1.mp3"
        self.music_gameover = "assets/gameover.mp3"
        self.hit_sound = pygame.mixer.Sound("assets/collision.mp3")

        # ASTEROIDS
        self.asteroid_images = []
        path = "assets/Asteroid"

        for file in os.listdir(path):
            if file.endswith(".png"):
                img = pygame.image.load(f"{path}/{file}").convert_alpha()
                img = pygame.transform.scale(img, (80, 80))
                self.asteroid_images.append(img)

        # VIDA
        self.heart_img = pygame.image.load("assets/heart.png").convert_alpha()

    def change_state(self, new_state):
        self.state = new_state

        pygame.mixer.music.stop()

        if new_state == "playing":
            self.menu.stop_music()
            pygame.mixer.music.load(self.music_game)

        elif new_state == "game_over":
            pygame.mixer.music.load(self.music_gameover)

        elif new_state == "menu":
            self.menu.music_playing = False

        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

    def handle_input(self, event):
        if self.state == "menu":
            result = self.menu.handle_input(event)

            if result == "Jogar":
                self.change_state("playing")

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
        if self.hit_timer > 0:
            self.hit_timer -= 1
            return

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
                    self.hit_sound.play()
                    self.hit_timer = 20
                    self.lives -= 1
                    self.asteroids.remove(asteroid)

                    if self.lives <= 0:
                        pygame.time.delay(500)
                        self.change_state("game_over")

            self.asteroids = [a for a in self.asteroids if a.rect.y < 600]

    def draw(self, screen):

        if self.state == "menu":
            self.menu.run(screen)

        elif self.state == "playing":
            screen.blit(self.bg_game, (0, 0))

            self.player.draw(screen)

            for asteroid in self.asteroids:
                asteroid.draw(screen)

            # SCORE
            score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
            screen.blit(score_text, (10, 10))

            # VIDAS
            for i in range(self.lives):
                screen.blit(self.heart_img, (10 + i * 30, 40))

        elif self.state == "game_over":
            screen.blit(self.bg_gameover, (0, 0))

            text = self.font.render("Pressione R", True, (255, 255, 255))
            screen.blit(text, (300, 400))

            score_text = self.font.render(f"Score final: {self.score}", True, (255, 255, 255))
            screen.blit(score_text, (250, 350))

        elif self.state == "controls":
            screen.blit(self.bg_game, (0, 0))

            text1 = self.font.render("CONTROLES", True, (255, 255, 255))
            text2 = self.font.render("Seta direita e Seta esquerda : mover nave", True, (255, 255, 255))
            text3 = self.font.render("R : reiniciar", True, (255, 255, 255))
            text4 = self.font.render("ESC : voltar", True, (255, 255, 255))

            screen.blit(text1, (300, 150))
            screen.blit(text2, (250, 250))
            screen.blit(text3, (250, 300))
            screen.blit(text4, (250, 350))
