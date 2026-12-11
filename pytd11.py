import pygame

pygame.init()

screen = pygame.display.set_mode((400, 400))
screen.fill((216, 216, 216))

pygame.draw.circle(screen, (255, 255, 0), (200, 200), 100)
pygame.draw.circle(screen, (0, 0, 0), (200, 200), 100, 1)

pygame.draw.circle(screen, (255, 0, 0), (150, 180), 20)
pygame.draw.circle(screen, (255, 0, 0), (250, 180), 15)

pygame.draw.circle(screen, (0, 0, 0), (150, 180), 8)
pygame.draw.circle(screen, (0, 0, 0), (250, 180), 7)

pygame.draw.line(screen, (0, 0, 0), (100, 120), (180, 170), 10)
pygame.draw.line(screen, (0, 0, 0), (220, 170), (300, 140), 10)

pygame.draw.rect(screen, (0, 0, 0), (150, 250, 100, 20))

pygame.display.flip()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
