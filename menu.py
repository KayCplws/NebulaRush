import pygame

class Menu:
    def __init__(self):
        self.options = ["Jogar", "Controles", "Sair"]
        self.selected = 0
        self.font = pygame.font.SysFont(None, 40)

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected = (self.selected - 1) % len(self.options)

            elif event.key == pygame.K_DOWN:
                self.selected = (self.selected + 1) % len(self.options)

            elif event.key == pygame.K_RETURN:
                return self.options[self.selected]

        return None

    def draw(self, screen):
        title = self.font.render("NEBULA RUSH", True, (255, 255, 255))
        screen.blit(title, (300, 100))

        for i, option in enumerate(self.options):
            color = (255, 255, 255) if i == self.selected else (150, 150, 150)
            text = self.font.render(option, True, color)
            screen.blit(text, (350, 250 + i * 50))