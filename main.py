import pygame
import math
from planetwork import Planet
pygame.init()

WIDTH = HEIGHT = 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PlanetSim")

WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLUE = (100, 149, 237)
GRAY = (80, 70, 81)
GOLD = (198, 123, 92)
RED = (188, 39, 50)

def main():
    running = True
    clock = pygame.time.Clock()

    sun = Planet(0, 0, 30, 1.98892e30, YELLOW)
    sun.sun = True

    # mercury = Planet(-0.39 * Planet.AU, 0, 6, 3.3011e23, GRAY)
    # venus = Planet(-0.72 * Planet.AU, 0, 15, 4.8675e24, GOLD)
    earth = Planet(-1 * Planet.AU, 0, 16, 5.9722e24, BLUE)
    # mars = Planet(-1.52 * Planet.AU, 0, 9, 6.3900e23, RED)

    planets = [sun, earth]
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        for planet in planets:
            pygame.draw(planet)

        pygame.display.update()

    pygame.quit()

main()