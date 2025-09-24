import pygame
import sys
from bouncing_ball_5_class_concept import ball, Ground
# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Circle")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0,0,255)
ORANGE = (175,100,0)
# Frame rate
FPS = 100
clock = pygame.time.Clock()

class MovingCircle:
    def __init__(self):
        #Objects
        self.earth = ball()
        self.moon = ball(accelaration=-1.625)
        self.jupiter = ball(accelaration=-24.79)
        self.g = Ground()

    def update(self):
        self.earth.move(self.g)
        self.moon.move(self.g)
        self.jupiter.move(self.g)

    def draw(self, surface):
        pygame.draw.circle(surface, BLUE, (WIDTH/2- WIDTH/4, HEIGHT - self.earth.position*40 - 10), 10)
        pygame.draw.circle(surface, BLACK, (WIDTH/2, HEIGHT - self.moon.position*40 - 10), 10)
        pygame.draw.circle(surface, ORANGE, (WIDTH/2 + WIDTH/4, HEIGHT - self.jupiter.position*40 - 10), 10)

def main():
    circle = MovingCircle()

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Update
        circle.update()

        # Draw
        screen.fill(WHITE)
        circle.draw(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
