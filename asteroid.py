import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand_degree = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid_1 = Asteroid(*self.position, new_radius)
        asteroid_1.velocity = self.velocity.rotate(rand_degree) * 1.2
        asteroid_2 = Asteroid(*self.position, new_radius)
        asteroid_2.velocity = self.velocity
        asteroid_2.velocity = self.velocity.rotate(-rand_degree) * 1.2
        asteroid_2.velocity = self.velocity * 1.2
