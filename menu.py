import pygame

class Menu:
    def __init__(self):
        self.options = ["Jogar", "Controles", "Sair"]
        self.selected = 0

        # FUNDO
        self.bg = pygame.image.load("assets/background_menu.png").convert()
        self.bg = pygame.transform.scale(self.bg, (800, 600))

        # FONTE
        self.font = pygame.font.Font("assets/fonts/taktuk-brush-font/TaktukBrush-woZxZ.otf", 40)

        # MÚSICA
        self.music = "assets/menu.mp3"
        self.music_playing = False

    def run(self, screen):
        # tocar música uma vez
        if not self.music_playing:
            pygame.mixer.music.load(self.music)
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(0.5)
            self.music_playing = True

        # fundo
        screen.blit(self.bg, (0, 0))

        # título
        title = self.font.render("NEBULA RUSH", True, (255, 255, 255))
        screen.blit(title, (280, 150))

        # opções
        for i, option in enumerate(self.options):
            is_selected = i == self.selected

            color = (255, 255, 0) if is_selected else (255, 255, 255)

            prefix = "> " if is_selected else "  "

            text = self.font.render(prefix + option, True, color)
            screen.blit(text, (300, 250 + i * 50))

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                self.selected = (self.selected - 1) % len(self.options)

            elif event.key == pygame.K_DOWN:
                self.selected = (self.selected + 1) % len(self.options)

            elif event.key == pygame.K_RETURN:
                return self.options[self.selected]

        return None

    def stop_music(self):
        pygame.mixer.music.stop()
        self.music_playing = False