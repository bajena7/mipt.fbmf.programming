import pygame

pygame.init()

screen = pygame.display.set_mode((600, 850))

brown = (200, 117, 59)
dark = (87, 50, 27)
black = (0, 0, 0)
green = (140, 175, 0)
white = (255, 255, 255)
pink = (226, 170, 135)
blue = (135, 205, 221)
gray = (153, 153, 153)

screen.fill((84, 68, 0))
pygame.draw.rect(screen, (128, 102, 0), (0, 380, 600, 470))

pygame.draw.rect(screen, (209, 255, 229), (330, 25, 260, 340))

pygame.draw.rect(screen, blue, (345, 35, 108, 92))
pygame.draw.rect(screen, blue, (470, 35, 105, 92))
pygame.draw.rect(screen, blue, (345, 150, 108, 200))
pygame.draw.rect(screen, blue, (470, 150, 105, 200))

pygame.draw.ellipse(screen, brown, (380, 485, 300, 115))
pygame.draw.ellipse(screen, dark, (380, 485, 300, 115), 1)

pygame.draw.ellipse(screen, brown, (67, 403, 400, 204))
pygame.draw.ellipse(screen, dark, (67, 403, 400, 204), 1)

pygame.draw.ellipse(screen, brown, (49, 495, 52, 90))
pygame.draw.ellipse(screen, dark, (49, 495, 52, 90), 1)

pygame.draw.ellipse(screen, brown, (345, 495, 130, 124))
pygame.draw.ellipse(screen, dark, (345, 495, 130, 124), 1)

pygame.draw.ellipse(screen, brown, (449, 574, 42, 102))
pygame.draw.ellipse(screen, dark, (449, 574, 42, 102), 1)

pygame.draw.ellipse(screen, brown, (97, 561, 96, 54))
pygame.draw.ellipse(screen, dark, (97, 561, 96, 54), 1)

pygame.draw.ellipse(screen, brown, (16, 418, 164, 146))
pygame.draw.ellipse(screen, dark, (16, 418, 164, 146), 1)

pygame.draw.polygon(screen, brown, [(12, 413), (54, 432), (24, 466)])
pygame.draw.polygon(screen, dark, [(12, 413), (54, 432), (24, 466)], 1)

pygame.draw.polygon(screen, brown, [(130, 430), (168, 407), (161, 462)])
pygame.draw.polygon(screen, dark, [(130, 430), (168, 407), (161, 462)], 1)

pygame.draw.polygon(screen, pink, [(18, 419), (48, 434), (26, 458)])
pygame.draw.polygon(screen, pink, [(137, 431), (162, 415), (157, 452)])

for x in [45, 115]:
    pygame.draw.ellipse(screen, green, (x, 474, 40, 46))
    pygame.draw.ellipse(screen, dark, (x, 474, 40, 46), 1)
    pygame.draw.ellipse(screen, black, (x + 23, 477, 6, 40))
    pygame.draw.ellipse(screen, white, (x + 9, 478, 9, 18))

pygame.draw.polygon(screen, pink, [(91, 524), (105, 524), (98, 532)])
pygame.draw.line(screen, dark, (98, 532), (98, 545), 1)

pygame.draw.arc(screen, dark, (84, 535, 14, 14), 3.14, 6.28, 1)
pygame.draw.arc(screen, dark, (98, 535, 14, 14), 3.14, 6.28, 1)

for i in range(3):
    pygame.draw.line(screen, dark, (77, 535 + i*5), (0, 525 + i*10), 1)
    pygame.draw.line(screen, dark, (119, 535 + i*5), (217, 524 + i*13), 1)

pygame.draw.lines(screen, gray, False,
                  [(120, 802), (150, 791), (180, 800),
                   (210, 805), (240, 793), (280, 799),
                   (310, 781)], 1)

pygame.draw.circle(screen, gray, (360, 745), 66)
pygame.draw.circle(screen, dark, (360, 745), 66, 1)

pygame.draw.arc(screen, dark, (290, 710, 110, 150), 0, 1.57, 2)
pygame.draw.arc(screen, dark, (300, 700, 110, 150), 0, 1.57, 2)
pygame.draw.arc(screen, dark, (315, 690, 105, 150), 0, 1.57, 2)

pygame.draw.arc(screen, dark, (328, 730, 80, 120), 1.57, 3.14, 2)
pygame.draw.arc(screen, dark, (342, 745, 80, 120), 1.57, 3.14, 2)

pygame.display.flip()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
