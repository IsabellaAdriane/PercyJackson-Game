
import pygame

from codigo.Const import (
    COLOR_GOLD,
    COLOR_WHITE,
    COLOR_DARK_BLUE,
    COLOR_GRAY,
    WINDOW_WIDTH,
    WINDOW_HEIGHT
)


class Menu:

    def __init__(self):

        self.title_font = pygame.font.Font("./assets/fontes_texto/fonte_titulo.ttf", 30)

        self.button_font = pygame.font.SysFont("Arial", 30)
        self.info_font = pygame.font.SysFont("Arial", 22)

        self.play_button = pygame.Rect(275, 270, 250, 55)
        self.controls_button = pygame.Rect(275, 350, 250, 55)
        self.back_button = pygame.Rect(275, 450, 250, 55)
        self.exit_button = pygame.Rect(275, 430, 250, 55)

        self.background = pygame.image.load("./assets/imagens/background_menu.png").convert_alpha()

        self.background = pygame.transform.smoothscale(
            self.background,
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )

    def draw_main_menu(self, window):

        window.blit(self.background, (0, 0))

        self.draw_button(window, self.play_button,"JOGAR")

        self.draw_button(window, self.controls_button, "CONTROLES")

        self.draw_button(window, self.exit_button,"SAIR")

    def draw_button(self, window, rect, text):

        mouse_position = pygame.mouse.get_pos()

        if rect.collidepoint(mouse_position):
            button_color = COLOR_GOLD
        else:
            button_color = COLOR_GRAY

        pygame.draw.rect(
            window,
            button_color,
            rect,
            border_radius=10
        )

        pygame.draw.rect(window,COLOR_WHITE, rect, 2, border_radius=10)

        text_surface = self.button_font.render(text,True, COLOR_DARK_BLUE)

        text_rect = text_surface.get_rect(center=rect.center)

        window.blit(text_surface, text_rect)

    def draw_controls(self, window):

        window.fill(COLOR_DARK_BLUE)

        title = self.title_font.render("CONTROLES",True, COLOR_GOLD)

        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 100))

        window.blit(title, title_rect)

        instructions = [
            "A - Movimentar para esquerda",
            "D - Movimentar para direita",
            "W / ESPACO - Pular",
            "J - Atacar com a espada",
            "ESC - Voltar ao menu"
        ]

        y_position = 200

        for instruction in instructions:

            text = self.info_font.render(instruction,True, COLOR_WHITE)

            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, y_position))

            window.blit(text, text_rect)

            y_position += 45

        self.draw_button(window, self.back_button, "VOLTAR")

    def handle_event(self, event, current_screen):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if current_screen == "MENU":

                if self.play_button.collidepoint(event.pos):
                    return "PLAY"

                if self.controls_button.collidepoint(event.pos):
                    return "CONTROLS"

                if self.exit_button.collidepoint(event.pos):
                    return "EXIT"

            elif current_screen == "CONTROLS":

                if self.back_button.collidepoint(event.pos):
                    return "MENU"

        if event.type == pygame.KEYDOWN:

            if (
                event.key == pygame.K_ESCAPE
                and current_screen == "CONTROLS"
            ):
                return "MENU"

        return None
