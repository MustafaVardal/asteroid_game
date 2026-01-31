from logger import log_event
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
import pygame
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius) 
        self.position = pygame.Vector2(x, y)

    def draw(self, screen):
        pygame.draw.circle(screen, "white",self.position, self.radius, LINE_WIDTH)

    
    def update(self, dt):
        self.position += self.velocity * dt
        
    def split(self):
        
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split") 

        random_angle= random.uniform(20,50)
        
        first_velocity= self.velocity.rotate(random_angle)
        second_velocity= self.velocity.rotate(-random_angle)
        
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        firstAst = Asteroid(self.position.x, self.position.y, new_radius)
        firstAst.velocity = first_velocity * 1.2 
        secondAst = Asteroid(self.position.x, self.position.y , new_radius)
        secondAst.velocity = second_velocity * 1.2
        
