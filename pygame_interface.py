import pygame
import sys

import bouncing_ball_class as bb

class user_interface():
    def __init__(self):
        pygame.init()

        ##Window dimensions
        WIDTH, HEIGHT = 800, 600
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Circle and Line")

        # Colors (R, G, B)
        WHITE = (255, 255, 255)
        BLUE = (0, 100, 255)
        RED = (255, 0, 0)
        BLACK = (0,0,0)

        # Circle properties
        circle_radius = 10
        circle_center = (WIDTH // 2, (HEIGHT -400)// 2)

        # Line properties
        line_y = HEIGHT - 50  # Position near the bottom
        line_start = (100, line_y)
        line_end = (WIDTH - 100, line_y)
        line_width = 5

        #Ball, World and Observer
        a_ball = bb.ball(10, e=0.5, g= -9.81)
        b_ball = bb.ball(10, e= 0.85, g = -9.81)
        a_world = bb.world()


        #mapping factor between simulation and visual co-ordinates
        factor = (line_y - circle_center[1])/(a_ball.position - a_world.ground)


        #Labels
        # Create a font object
        font = pygame.font.SysFont("Arial", 36)  # You can change font name and size
        time_surface = font.render("{:0.1f}".format(0), True, BLACK)  # Anti-aliased text
        pos_surface = font.render("{:0.1f}".format(0), True, BLACK)  # Anti-aliased text
        bounce_surface = font.render("{:0.1f}".format(0), True, BLACK)  # Anti-aliased text


        # Position of the label
        time_rect = time_surface.get_rect(center=(WIDTH -200, 50))
        pos_rect = time_surface.get_rect(center=(WIDTH -200, 100))

        # Main loop
        clock = pygame.time.Clock()
        time = 0
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            #Simulation Steps
            a_ball.move()
            b_ball.move()
            if a_ball.position < a_world.ground:
                a_ball.bounce(a_world.ground)

            if b_ball.position < a_world.ground:
                b_ball.bounce(a_world.ground)


            #Map Sim coordinates to Visual coordinates
            a_circle_center = (WIDTH // 2 + 100,(line_y - a_ball.position*factor) - circle_radius)
            b_circle_center = (WIDTH // 2 - 100,(line_y - b_ball.position*factor) - circle_radius)


            # Fill background
            screen.fill(WHITE)

            # Draw circle
            pygame.draw.circle(screen, BLUE, a_circle_center, circle_radius)
            pygame.draw.circle(screen, BLACK, b_circle_center, circle_radius)

            # Draw line
            pygame.draw.line(screen, RED, line_start, line_end, line_width)

            # Draw label
            time = time + 0.01
            time_surface = font.render("Time : {:0.1f}".format(time), True, BLACK) 
            screen.blit(time_surface, time_rect)
            pos_surface = font.render("Position : {:0.0f}".format(a_ball.position), True, BLACK) 
            screen.blit(pos_surface, pos_rect)

            # Update display
            pygame.display.flip()
            clock.tick(100)  # Limit to 100 FPS

if __name__ == "__main__":
    a = user_interface()

