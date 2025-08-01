import pygame

pygame.init()

WIDTH, HEIGHT = 600,600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("My Pygame Window")

screen.fill((0, 204, 153))

for i in range(5):
    x = 100 + i * 100
    pygame.draw.circle(screen, (0, 0, 255), (x, 200), 30)
    pygame.draw.rect(screen, (255, 0, 0), (x - 40, 250, 80, 40))

pygame.display.update()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()

