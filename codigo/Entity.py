
from abc import ABC, abstractmethod

import pygame


class Entity(ABC):

    def __init__(self, name, position, size, color, speed, health):

        self.name = name
        self.speed = speed
        self.health = health

        self.surf = pygame.Surface(size)
        self.surf.fill(color)

        self.rect = self.surf.get_rect(center=position)

    @abstractmethod
    def move(self, target=None):
        pass

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)

    def is_alive(self):
        return self.health > 0
