
import pygame

from codigo.Const import (
    WINDOW_WIDTH,
    GROUND_Y,
    PLAYER_SPEED,
    PLAYER_HEALTH,
    PLAYER_SIZE
)
from codigo.Entity import Entity


class Player(Entity):

    def __init__(self):

        super().__init__(
            name="Percy",
            position=(100, 420),
            size=(50, 80),
            color=(30, 100, 220),
            speed=PLAYER_SPEED,
            health=PLAYER_HEALTH
        )

        self.velocity_y = 0
        self.gravity = 0.8
        self.jump_strength = -15

        self.ground_y = GROUND_Y
        self.on_ground = True

        self.attacking = False
        self.attack_timer = 0
        self.attack_frame_index = 0

        self.direction = "right"

        self.run_sheet = pygame.image.load("assets/percy/Run.png").convert_alpha()

        self.idle_sheet = pygame.image.load("assets/percy/Idle.png").convert_alpha()

        self.jump_sheet = pygame.image.load("assets/percy/Jump.png").convert_alpha()

        self.attack_sheet = pygame.image.load("assets/percy/Attack.png").convert_alpha()

        self.run_frames = self.load_frames(self.run_sheet, 8)
        self.idle_frames = self.load_frames(self.idle_sheet, 7)
        self.jump_frames = self.load_frames(self.jump_sheet, 4)
        self.attack_frames = self.load_frames(self.attack_sheet, 4)

        self.frame_index = 0
        self.animation_timer = 0
        self.animation_speed = 6
        self.current_animation = "idle"

        self.surf = self.idle_frames[0]

        self.rect = self.surf.get_rect(midbottom=(100, self.ground_y))

    def load_frames(self, sprite_sheet, frame_count):

        frames = []

        for index in range(frame_count):

            frame = sprite_sheet.subsurface((index * 128, 0, 128, 128))

            frame = pygame.transform.scale(frame, PLAYER_SIZE)

            frames.append(frame)

        return frames

    def move(self, target=None):

        keys = pygame.key.get_pressed()
        moving = False

        if keys[pygame.K_a]:
            self.rect.x -= self.speed
            self.direction = "left"
            moving = True

        elif keys[pygame.K_d]:
            self.rect.x += self.speed
            self.direction = "right"
            moving = True

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WINDOW_WIDTH, self.rect.right)

        if not self.on_ground:
            self.change_animation("jump")

        elif moving:
            self.change_animation("run")

        else:
            self.change_animation("idle")

    def change_animation(self, animation):

        if self.current_animation != animation:
            self.current_animation = animation
            self.frame_index = 0
            self.animation_timer = 0

    def jump(self):

        if self.on_ground:
            self.velocity_y = self.jump_strength
            self.on_ground = False

    def apply_gravity(self):

        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        if self.rect.bottom >= self.ground_y:
            self.rect.bottom = self.ground_y
            self.velocity_y = 0
            self.on_ground = True

    def attack(self):

        if not self.attacking:
            self.attacking = True
            self.attack_timer = 16
            self.attack_frame_index = 0

    def update_attack(self):

        if self.attacking:

            self.attack_timer -= 1

            elapsed = 16 - self.attack_timer

            self.attack_frame_index = min(
                3,
                elapsed // 4
            )

            if self.attack_timer <= 0:
                self.attacking = False
                self.attack_frame_index = 0

    def update_animation(self):

        if self.attacking:
            frames = self.attack_frames
            self.frame_index = self.attack_frame_index

        elif self.current_animation == "idle":
            frames = self.idle_frames

        elif self.current_animation == "run":
            frames = self.run_frames

        else:
            frames = self.jump_frames

        if not self.attacking:

            self.animation_timer += 1

            if self.animation_timer >= self.animation_speed:

                self.animation_timer = 0
                self.frame_index = (self.frame_index + 1) % len(frames)

        self.surf = frames[self.frame_index]

        if self.direction == "right":
            self.surf = pygame.transform.flip(
                self.surf, True, False
            )

        bottom = self.rect.bottom
        centerx = self.rect.centerx

        self.rect = self.surf.get_rect(
            midbottom=(centerx, bottom)
        )
