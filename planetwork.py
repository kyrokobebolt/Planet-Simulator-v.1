import pygame
import math

WIDTH = 500
HEIGHT = 800

class Planet:
    AU = 149.6e6 * 1000 
    G = 6.67428e-11
    SCALE = 150 / AU
    TIMESTEP = 3600 * 24 * 1.5

    def __init__(self, x, y, radius, mass, color, maxpoint):
        self.x, self.y = x, y
        self.radius, self.mass, self.color = radius, mass, color
        self.maxpoint = maxpoint

        self.sun = False
        self.distance_to_sun = 0
        self.orbit = []
        
        self.x_vel = self.y_vel = 0

    def draw(self, window):
        x = self.x * self.SCALE + (WIDTH / 2)
        y = self.y * self.SCALE + (HEIGHT / 2)           

        if len(self.orbit) > 2:
            updated_points = []
            for point in self.orbit:
                px, py = point
                px = px * self.SCALE + (WIDTH / 2)
                py = py * self.SCALE + (HEIGHT / 2)
                updated_points.append((px, py))
            
            pygame.draw.lines(window, self.color, False, updated_points, 2)

        pygame.draw.circle(window, self.color, (x,y), self.radius)

    def attraction(self, other):
        other_x, other_y = other.x, other.y
        dist_x = other_x - self.x
        dist_y = other_y - self.y
        distance = math.sqrt(dist_x ** 2 + dist_y ** 2)

        if other.sun:
            self.distance_to_sun = distance
        
        force = self.G * self.mass * other.mass / distance ** 2
        angle = math.atan2(dist_y, dist_x)
        force_x = force * math.cos(angle)
        force_y = force * math.sin(angle)
        return force_x, force_y
    
    def update_position(self, planets):
        total_fx = total_fy = 0
        for planet in planets:
            if self == planet:
                continue

            fx, fy = self.attraction(planet)
            total_fx += fx
            total_fy += fy

        # F = ma, so a = F/m, and a = v/t, so v = at
        self.x_vel += total_fx / self.mass * self.TIMESTEP 
        self.y_vel += total_fy / self.mass * self.TIMESTEP

        self.x += self.x_vel * self.TIMESTEP
        self.y += self.y_vel * self.TIMESTEP
        self.orbit.append((self.x, self.y))

        if len(self.orbit) > (self.maxpoint * 1000):
            self.orbit.pop(0)