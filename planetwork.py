import pygame
from main import WIDTH, HEIGHT

class Planet():
    AU = 149.6e6 * 1000 
    G = 6.67428e-11
    SCALE = 175 / AU
    TIMESTEP = 3600 * 24

    def __init__(self, x, y, radius, mass, color):
        self.x = x
        self.y = y
        self.radius = radius
        self.mass = mass
        self.color = color

        self.sun = False
        self.orbit = []
        
        self.x_vel = 0
        self.y_vel = 0

    def draw(self, window):
        x = self.x * self.SCALE + (WIDTH / 2)
        y = self.y * self.SCALE + (HEIGHT / 2)
        pygame.draw.circle(window, self.color, (x,y), self.radius)