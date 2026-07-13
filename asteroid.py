import pygame, random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
        self.radius = radius
        
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        pass

    def update(self, dt) :
        self.position += self.velocity * dt
        pass

    def split(self) :
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        new_vector1 = self.velocity.rotate(angle)
        new_vector2 = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        sub_asteriod1 = Asteroid(self.position, self.position, new_radius)
        sub_asteriod2 = Asteroid(self.position, self.position, new_radius)
        sub_asteriod1.velocity = (new_vector1 * 1.2)
        sub_asteriod2.velocity = (-(new_vector2 * 1.2))
        pass
        