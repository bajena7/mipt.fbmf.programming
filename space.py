import pygame
import random

pygame.init()

W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Звездный сборщик")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 56)


def reset():
    ship = pygame.Rect(W // 2 - 15, H - 80, 30, 40)
    return ship, [], [], 0


ship, asteroids, stars, score = reset()
game_over = False
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                ship, asteroids, stars, score = reset()
                game_over = False

    if not game_over:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            ship.x -= 6

        if keys[pygame.K_RIGHT]:
            ship.x += 6

        ship.x = max(0, min(ship.x, W - ship.width))

        if random.random() < 0.02:
            x = random.randint(0, W - 40)
            asteroids.append(pygame.Rect(x, -40, 40, 40))

        if random.random() < 0.04:
            x = random.randint(0, W - 16)
            stars.append(pygame.Rect(x, -16, 16, 16))

        for a in asteroids[:]:
            a.y += 5

            if a.y > H:
                asteroids.remove(a)

            elif a.colliderect(ship):
                game_over = True

        for s in stars[:]:
            s.y += 3

            if s.y > H:
                stars.remove(s)

            elif s.colliderect(ship):
                stars.remove(s)
                score += 1

    screen.fill((10, 10, 30))

    for i in range(0, W, 50):
        pygame.draw.circle(screen, (60, 60, 90), (i, (i * 7) % H), 1)

    for s in stars:
        pygame.draw.circle(screen, (100, 100, 0), s.center, 10)
        pygame.draw.circle(screen, (255, 230, 50), s.center, 6)

    for a in asteroids:
        pygame.draw.circle(screen, (200, 50, 50), a.center, a.width // 2)

    pygame.draw.polygon(screen, (200, 220, 255), [(ship.centerx, ship.top), (ship.left, ship.bottom), (ship.right, ship.bottom)])

    txt = font.render(f"Счёт: {score}", True, (255, 255, 255))
    screen.blit(txt, (20, 20))

    if game_over:
        over = big_font.render("ИГРА ОКОНЧЕНА", True, (255, 80, 80))

        screen.blit(over, (W // 2 - over.get_width() // 2, H // 2 - 60))

        hint = font.render("Нажмите R для запуска", True, (220, 220, 220))

        screen.blit(hint, (W // 2 - hint.get_width() // 2, H // 2 + 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
