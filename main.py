import pygame
import math
from planetwork import Planet
pygame.init()

WIDTH = HEIGHT = 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PlanetSim")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (100, 149, 237)
GRAY = (80, 70, 81)
GOLD = (198, 123, 92)
RED = (188, 39, 50)

def main():
    running = True
    clock = pygame.time.Clock()

    sun = Planet(0, 0, 30, 1.98892e30, YELLOW, 0.1)
    sun.sun = True

    mercury = Planet(-0.387 * Planet.AU, 0, 8, 3.3011e23, GRAY, 0.5)
    mercury.y_vel = (47.4 * 1.16) * 1000 

    venus = Planet(-0.723 * Planet.AU, 0, 14, 4.8675e24, GOLD, 1)
    venus.y_vel = (35.02 * 1.16) * 1000

    earth = Planet(-1 * Planet.AU, 0, 16, 5.9722e24, BLUE, 1)
    earth.y_vel = (29.783 * 1.16) * 1000 

    mars = Planet(-1.524 * Planet.AU, 0, 12, 6.3900e23, RED, 3)
    mars.y_vel = (24.07 * 1.16) * 1000

    planets = [sun, mercury, venus, earth, mars]
    
    while running:
        clock.tick(60)
        WIN.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        for planet in planets:
            planet.update_position(planets)
            planet.draw(WIN)

        pygame.display.update()

    pygame.quit()

main()