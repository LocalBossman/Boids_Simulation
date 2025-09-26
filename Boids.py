# Example file showing a circle moving on screen
import pygame
import random

WIDTH = 1280
HEIGHT = 720

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

class Boid():
    def __init__(self, x , y):
        self.position = pygame.Vector2(x,y)

    def draw (self, screen):
        top = pygame.Vector2(self.position.x, self.position.y)
        right = pygame.Vector2(self.position.x+2, self.position.y+2)
        left = pygame.Vector2(self.position.x-2,self.position.y-2)
        pygame.draw.polygon(screen, "green", [top, left, right], 2)

def create_boids(total_num_boids):
    for _ in range(total_num_boids):
        newBoid = Boid(random.uniform(0,WIDTH), random.uniform(0,HEIGHT))
        boids_list.append(newBoid)

    boids_list = [Boid(random.uniform(0,WIDTH), random.uniform(0,HEIGHT)) for _ in range(total_num_boids)]

def main():

    boids = create_boids(100)
    running = True

    while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")




    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

    pygame.quit()