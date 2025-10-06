# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def dogbark(self, bark):
#         print(f"{self.name} is barking")

import pygame
pygame.init()
dis=pygame.display.set_mode ((500,400))
pygame.display.update()
dis_over=False
while not dis_over:
    r = pygame.Rect(150, 190, 200, 200)
    color = (255, 0, 0)
    pygame.draw.rect(dis, color, r, 0)
    r = pygame.Rect(270, 220, 50,50)
    color = (100, 20, 130)
    pygame.draw.rect(dis, color, r, 0)
    r= pygame.Rect(210, 290, 50, 100)
    color = (100, 20, 130)
    pygame.draw.rect(dis, color, r, 0)
    pygame.draw.line()
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print(event)
            pygame.quit()

quit()

