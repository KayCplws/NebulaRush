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
        screen.fill((0, 0, 0))

        title = self.font.render("NEBULA RUSH", True, (255, 255, 255))
        screen.blit(title, (400 - title.get_width() // 2, 100))

        for i, option in enumerate(self.options):
            if i == self.selected:
                color = (255, 255, 255)
            else:
                color = (150, 150, 150)

            text = self.font.render(option, True, color)
            screen.blit(text, (400 - text.get_width() // 2, 250 + i * 50))
