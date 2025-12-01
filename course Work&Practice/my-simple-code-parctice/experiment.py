import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up display
width, height = 400, 300
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Simple Animation")

# Set up the square
square_size = 50
square_color = (255, 0, 0)  # Red
square_position = [width // 2 - square_size // 2, height // 2 - square_size // 2]
speed = 5

# Main game loop
while True:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move the square
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and square_position[0] > 0:
        square_position[0] -= speed
    if keys[pygame.K_RIGHT] and square_position[0] < width - square_size:
        square_position[0] += speed
    if keys[pygame.K_UP] and square_position[1] > 0:
        square_position[1] -= speed
    if keys[pygame.K_DOWN] and square_position[1] < height - square_size:
        square_position[1] += speed

    # Update display
    screen.fill((255, 255, 255))  # White background
    pygame.draw.rect(screen, square_color, (square_position[0], square_position[1], square_size, square_size))

    pygame.display.flip()

    # Set the frames per second
    pygame.time.Clock().tick(30)
