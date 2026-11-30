import pygame



pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
image = pygame.image.load("player.png")

player = [50, 400]
gravity = 0
jump = False
SPEED = 45

is_starting = True
while is_starting:
    if player[1] == 300:
        gravity = +5
    if player[1] == 400:
        gravity = 0
        jump = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_starting = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and not jump:
                gravity = -5
                jump = True

    player[1] += gravity
    screen.fill((255, 255, 255))
    screen.blit(image, player)
    pygame.display.flip()
    clock.tick(SPEED)

pygame.quit()
