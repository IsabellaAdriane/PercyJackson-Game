
import pygame

from codigo.Const import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    FPS,
    COLOR_BLUE,
    COLOR_WHITE
)

from codigo.Menu import Menu
from codigo.Player import Player
from codigo.Enemy import Enemy


class Game:

    def __init__(self):

        pygame.init()
        pygame.mixer.init()

        self.window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

        pygame.display.set_caption("Percy Jackson vs Medusa")

        self.clock = pygame.time.Clock()
        self.running = True

        self.background = pygame.image.load("assets/imagens/background_batalha1.png").convert()

        self.background = pygame.transform.scale(
            self.background,
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )

        self.result_title_font = pygame.font.SysFont("Arial", 60, bold=True)

        self.result_text_font = pygame.font.SysFont("Arial", 30)

        self.menu = Menu()
        self.player = Player()
        self.enemy = Enemy()

        self.current_screen = "MENU"

        self.tocar_musica_menu()

    def tocar_musica_menu(self):

        pygame.mixer.music.load("assets/musicas/musica_menu.aiff")

        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

    def tocar_musica_batalha(self):

        pygame.mixer.music.load("assets/musicas/musica_batalha.mp3")

        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

    def start_game(self):

        self.player = Player()
        self.enemy = Enemy()

        self.tocar_musica_batalha()

        self.current_screen = "PLAYING"

    def run(self):

        while self.running:

            self.clock.tick(FPS)

            self.handle_events()
            self.update()
            self.draw()

        pygame.quit()

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False
                continue

            if self.current_screen in ["MENU", "CONTROLS"]:

                action = self.menu.handle_event(event, self.current_screen)

                if action == "PLAY":
                    self.start_game()

                elif action == "CONTROLS":
                    self.current_screen = "CONTROLS"

                elif action == "MENU":
                    self.current_screen = "MENU"

                elif action == "EXIT":
                    self.running = False

            elif self.current_screen == "PLAYING":

                if event.type == pygame.KEYDOWN:

                    if event.key in (pygame.K_SPACE, pygame.K_w):
                        self.player.jump()

                    elif event.key == pygame.K_j:
                        self.player.attack()

            elif self.current_screen in ["VICTORY", "DEFEAT"]:

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_RETURN:

                        self.tocar_musica_menu()

                        self.current_screen = "MENU"

                    elif event.key == pygame.K_ESCAPE:
                        self.running = False

    def update(self):

        if self.current_screen != "PLAYING":
            return

        self.player.move()
        self.player.apply_gravity()
        self.player.update_attack()
        self.player.update_animation()

        self.enemy.move(self.player)
        self.enemy.attack(self.player)
        self.enemy.update_attack()
        self.enemy.update_animation()

        self.check_attack_collision()

        if not self.enemy.is_alive():
            self.current_screen = "VICTORY"

        elif not self.player.is_alive():
            self.current_screen = "DEFEAT"

    def draw(self):

        if self.current_screen == "MENU":

            self.menu.draw_main_menu(self.window)

        elif self.current_screen == "CONTROLS":

            self.menu.draw_controls(self.window)

        elif self.current_screen == "PLAYING":

            self.draw_arena()

        elif self.current_screen in ["VICTORY", "DEFEAT"]:

            self.draw_result()

        pygame.display.flip()

    def draw_arena(self):

        self.window.blit(self.background,(0, 0))

        self.window.blit(self.player.surf, self.player.rect)

        self.window.blit(self.enemy.surf, self.enemy.rect)

        self.draw_player_health()
        self.draw_enemy_health()

    def get_attack_rect(self):

        if self.player.direction == "right":

            return pygame.Rect(self.player.rect.right - 5, self.player.rect.y + 20, 40, 30)

        return pygame.Rect(self.player.rect.left - 35, self.player.rect.y + 20, 40, 30)

    def check_attack_collision(self):

        if self.player.attacking:

            attack_rect = self.get_attack_rect()

            if attack_rect.colliderect(self.enemy.rect):

                if not self.enemy.hit_by_player:

                    self.enemy.take_damage(20)
                    self.enemy.hit_by_player = True

        else:

            self.enemy.hit_by_player = False

    def draw_player_health(self):

        pygame.draw.rect(self.window,(100, 0, 0),(20, 20, 200, 20))

        health_width = max(0, int(self.player.health * 2))

        pygame.draw.rect(self.window,(0, 220, 0),(20, 20, health_width, 20))

    def draw_enemy_health(self):

        pygame.draw.rect(self.window,(100, 0, 0),(WINDOW_WIDTH - 220, 20, 200, 20))

        health_width = max(0, int(self.enemy.health))

        pygame.draw.rect(self.window,(0, 220, 0),(WINDOW_WIDTH - 220, 20, health_width, 20))

    def draw_result(self):

        self.window.fill(COLOR_BLUE)

        if self.current_screen == "VICTORY":

            title = self.result_title_font.render("VOCÊ VENCEU!",True,(0, 255, 0))

        else:

            title = self.result_title_font.render("VOCE PERDEU!",True,(255, 0, 0))

        instruction = self.result_text_font.render("Pressione ENTER para voltar ao menu",True, COLOR_WHITE)

        exit_text = self.result_text_font.render("Pressione ESC para sair",True,COLOR_WHITE)

        self.window.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 220)))

        self.window.blit(instruction, instruction.get_rect(center=(WINDOW_WIDTH // 2, 330)))

        self.window.blit(exit_text, exit_text.get_rect(center=(WINDOW_WIDTH // 2, 380)))
