import pygame
import random
from logger import log_event
from constants import *
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        unit_vector = pygame.Vector2(self.velocity)
        rotated_vector1 = unit_vector.rotate(angle)
        rotated_vector2 = unit_vector.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        sm_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        sm_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        sm_asteroid1.velocity = rotated_vector1 * 1.2
        sm_asteroid2.velocity = rotated_vector2 * 1.2
