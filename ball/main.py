import pygame

pygame.init()

WIDTH, HEIGHT = 400, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Ball")

WHITE = (255, 255, 255)
RED = (255, 0, 0)

radius = 25
x = WIDTH // 2
y = HEIGHT // 2
step = 5

done = False
clock = pygame.time.Clock()

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

        
    if pygame.key.get_pressed()[pygame.K_UP]:
        if y - step >= radius:
             y -= step

    if pygame.key.get_pressed()[pygame.K_DOWN]:
        if y + step <= HEIGHT - radius:
            y += step

    if pygame.key.get_pressed()[pygame.K_LEFT]:
        if x - step >= radius:
            x -= step

    if pygame.key.get_pressed()[pygame.K_RIGHT]:
        if x + step <= WIDTH - radius:
            x += step

    screen.fill(WHITE)
    pygame.draw.circle(screen, RED, (x, y), radius)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()