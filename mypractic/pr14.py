import pygame
from pygame.color import THECOLORS
pygame.init()
dis=pygame.display.set_mode ((500,400))
dis.fill(THECOLORS['black'])
pygame.display.update()
dis_over=False
while not dis_over:
    r = pygame.Rect (40,40,40,40)
    color = (150,100,100)
    pygame.draw.rect(dis, color, r, 0)
    for i in range(9
                   ):
        r = pygame.Rect(40 + i * 50, 40, 40, 40)
        pygame.draw.rect(dis, color, r)
    pygame.display.update()
quit()