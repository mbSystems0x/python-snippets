import pygame

window_widthe = 1000
window_height = 1000

pygame.font.init()

window = pygame.display.set_mode((window_widthe, window_height))
exit = False

while not exit:
    window.fill((0,0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True


    pygame.display.update()