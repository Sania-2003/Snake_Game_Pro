import math
import pygame
import random
from settings import *


class Food:

    def __init__(self):
        self.position = (0, 0)
        self.image = pygame.image.load(APPLE).convert_alpha()
        self.image = pygame.transform.scale(self.image, (CELL_SIZE, CELL_SIZE))
        self.pulse = 0.0
        self.generate([])

    def generate(self, snake_body=None, avoid_right_columns=0):
        snake_body = snake_body or []
        max_x = GRID_WIDTH - avoid_right_columns if avoid_right_columns else GRID_WIDTH
        free_cells = [
            (x, y)
            for x in range(max_x)
            for y in range(GRID_HEIGHT)
            if (x, y) not in snake_body
        ]

        if free_cells:
            self.position = random.choice(free_cells)
        else:
            self.position = self.position

    def draw(self, screen):
        self.pulse += 0.08
        scale = 1.0 + math.sin(self.pulse) * 0.08
        size = max(10, int(CELL_SIZE * scale))

        x = self.position[0] * CELL_SIZE
        y = self.position[1] * CELL_SIZE
        center = (x + CELL_SIZE // 2, y + CELL_SIZE // 2)
        glow_radius = int(CELL_SIZE * 0.7)

        pygame.draw.circle(screen, (255, 220, 120, 120), center, glow_radius)
        pygame.draw.circle(screen, (255, 255, 255), center, glow_radius, 2)

        image = pygame.transform.smoothscale(self.image, (size, size))
        offset = (CELL_SIZE - size) // 2
        screen.blit(image, (x + offset, y + offset))
