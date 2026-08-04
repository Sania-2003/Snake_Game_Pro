import pygame
from settings import *

DIRECTION_MAP = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0)
}


class Snake:

    def __init__(self):
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2

        self.body = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y)
        ]
        self.direction = (1, 0)
        self.should_grow = False

        self.head_image = pygame.image.load(SNAKE_HEAD).convert_alpha()
        self.body_image = pygame.image.load(SNAKE_BODY).convert_alpha()

        self.head_image = pygame.transform.scale(self.head_image, (CELL_SIZE, CELL_SIZE))
        self.body_image = pygame.transform.scale(self.body_image, (CELL_SIZE, CELL_SIZE))

    def change_direction(self, direction):
        new_direction = DIRECTION_MAP.get(direction, self.direction)
        if new_direction != (-self.direction[0], -self.direction[1]):
            self.direction = new_direction

    def move(self):
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        self.body.insert(0, (head_x + dx, head_y + dy))

        if not self.should_grow:
            self.body.pop()
        else:
            self.should_grow = False

    def grow(self):
        self.should_grow = True

    def check_collision(self):
        head = self.body[0]
        if head[0] < 0 or head[0] >= GRID_WIDTH or head[1] < 0 or head[1] >= GRID_HEIGHT:
            return True

        if head in self.body[1:]:
            return True

        return False

    def draw(self, screen):
        for index, segment in enumerate(self.body):
            x = segment[0] * CELL_SIZE
            y = segment[1] * CELL_SIZE

            if index == 0:
                angle = 0
                if self.direction == (1, 0):
                    angle = 270
                elif self.direction == (-1, 0):
                    angle = 90
                elif self.direction == (0, 1):
                    angle = 180

                head = pygame.transform.rotate(self.head_image, angle)
                screen.blit(head, (x, y))
            else:
                intensity = max(0, 220 - index * 10)
                shade = (0, intensity, 150 + min(index * 5, 80), 140)
                segment_surface = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
                pygame.draw.rect(segment_surface, shade, (0, 0, CELL_SIZE, CELL_SIZE), border_radius=8)
                screen.blit(segment_surface, (x, y))
                screen.blit(self.body_image, (x, y))
