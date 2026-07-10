import pygame
import sys

pygame.init()

# Screen size
width = 600
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Running Snake")

# Colors
white = (255, 255, 255)
green = (0, 200, 0)

# Snake settings
x = width // 2
y = height // 2
block = 20
speed = 5

dx = block
dy = 0

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                dx = -block
                dy = 0
            if event.key == pygame.K_RIGHT:
                dx = block
                dy = 0
            if event.key == pygame.K_UP:
                dx = 0
                dy = -block
            if event.key == pygame.K_DOWN:
                dx = 0
                dy = block

    x += dx
    y += dy

    screen.fill(white)
    pygame.draw.rect(screen, green, (x, y, block, block))

    pygame.display.update()
    clock.tick(speed)
