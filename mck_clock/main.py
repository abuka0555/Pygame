import pygame
import datetime
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey Clock")

clock = pygame.time.Clock()

background = pygame.image.load("mck_clock/images/mickeyclock.jpeg")
background = pygame.transform.scale(background, (500, 500))

center_x = WIDTH // 2
center_y = HEIGHT // 2

done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    now = datetime.datetime.now()
    minutes = now.minute
    seconds = now.second

    minute_angle = minutes * 6 - 90
    second_angle = seconds * 6 - 90

    minute_length = 120
    second_length = 140

    minute_x = center_x + minute_length * math.cos(math.radians(minute_angle))
    minute_y = center_y + minute_length * math.sin(math.radians(minute_angle))

    second_x = center_x + second_length * math.cos(math.radians(second_angle))
    second_y = center_y + second_length * math.sin(math.radians(second_angle))

    screen.fill((255, 255, 255))

    screen.blit(background, (center_x - 250, center_y - 250))

    pygame.draw.line(screen, (0, 0, 0), (center_x, center_y), (minute_x, minute_y), 8)
    pygame.draw.line(screen, (255, 0, 0), (center_x, center_y), (second_x, second_y), 4)

    pygame.draw.circle(screen, (0, 0, 0), (center_x, center_y), 10)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()