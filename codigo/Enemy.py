
import pygame

from codigo.Const import ENEMY_SPEED, ENEMY_HEALTH, ENEMY_SIZE, GROUND_Y
from codigo.Entity import Entity


class Enemy(Entity):

    def __init__(self):

        super().__init__(
            name="Medusa",
            position=(600, 420),
            size=(120, 120),
            color=(0, 180, 0),
            speed=ENEMY_SPEED,
            health=ENEMY_HEALTH
        )

        # CARREGAMENTO DAS SPRITES
        self.idle_sheet = pygame.image.load("assets/medusa/Idle.png").convert_alpha()

        self.run_sheet = pygame.image.load("assets/medusa/Run.png").convert_alpha()

        self.attack_sheet = pygame.image.load("assets/medusa/Attack.png").convert_alpha()

        self.idle_frames = self.load_frames(self.idle_sheet, 5)
        self.run_frames = self.load_frames(self.run_sheet, 7)
        self.attack_frames = self.load_frames(self.attack_sheet, 10)

        self.frame_index = 0
        self.animation_timer = 0
        self.animation_speed = 6
        self.current_animation = "idle"

        self.surf = self.idle_frames[0]

        self.rect = self.surf.get_rect(midbottom=(600, GROUND_Y))

        self.direction = "left"

        self.attacking = False
        self.attack_frame_index = 0
        self.attack_animation_timer = 0

        self.attack_cooldown = 60
        self.attack_cooldown_timer = 0

        self.attack_damage = 10
        self.attack_range = 80
        self.attack_distance = 80

        self.hit_by_player = False

    def load_frames(self, sprite_sheet, frame_count):

        frames = []

        for index in range(frame_count):

            frame = sprite_sheet.subsurface((index * 128, 0, 128, 128))

            frame = pygame.transform.scale(frame, ENEMY_SIZE)

            frames.append(frame)

        return frames

    def move(self, player):

        if self.attacking:
            return

        distance = abs(player.rect.centerx - self.rect.centerx)

        moving = False

        if distance > self.attack_distance:

            if player.rect.centerx < self.rect.centerx:

                self.rect.x -= self.speed
                self.direction = "left"
                moving = True

            elif player.rect.centerx > self.rect.centerx:

                self.rect.x += self.speed
                self.direction = "right"
                moving = True

        if moving:
            self.change_animation("run")
        else:
            self.change_animation("idle")

    def change_animation(self, animation):

        if self.current_animation != animation:

            self.current_animation = animation
            self.frame_index = 0
            self.animation_timer = 0

    def attack(self, player):

        distance = abs(player.rect.centerx - self.rect.centerx)

        if (
            distance <= self.attack_range
            and self.attack_cooldown_timer <= 0
            and not self.attacking
        ):

            self.attacking = True
            self.attack_frame_index = 0
            self.attack_animation_timer = 0

            self.attack_cooldown_timer = self.attack_cooldown

            player.take_damage(self.attack_damage)

    def update_attack(self):

        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= 1

        if self.attacking:

            self.attack_animation_timer += 1

            if self.attack_animation_timer >= self.animation_speed:

                self.attack_animation_timer = 0
                self.attack_frame_index += 1

                if self.attack_frame_index >= len(self.attack_frames):

                    self.attack_frame_index = 0
                    self.attacking = False

    def update_animation(self):

        if self.attacking:

            self.surf = self.attack_frames[
                self.attack_frame_index
            ]

        elif self.current_animation == "idle":

            frames = self.idle_frames

            self.animation_timer += 1

            if self.animation_timer >= self.animation_speed:

                self.animation_timer = 0
                self.frame_index = (
                    self.frame_index + 1
                ) % len(frames)

            self.surf = frames[self.frame_index]

        elif self.current_animation == "run":

            frames = self.run_frames

            self.animation_timer += 1

            if self.animation_timer >= self.animation_speed:

                self.animation_timer = 0
                self.frame_index = (
                    self.frame_index + 1
                ) % len(frames)

            self.surf = frames[self.frame_index]

        if self.direction == "left":

            self.surf = pygame.transform.flip(
                self.surf, True, False
            )

        self.update_rect()

    def update_rect(self):

        bottom = self.rect.bottom
        centerx = self.rect.centerx

        self.rect = self.surf.get_rect(
            midbottom=(centerx, bottom)
        )
