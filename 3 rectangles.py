import pygame
pygame.init()
screen = pygame.display.set_mode((500,500))


class rectangle():

    def __init__(self,color,dimensions):
        self.rect_surf = screen
        self.rect_color = color
        self.rect_dimensions = dimensions

    def draw(self):
        self.Draw_Rect=pygame.draw.rect(self.rect_surf, self.rect_color, self.rect_dimensions)
        
greenRect = rectangle("green", (80,158,20,30))
blueRect = rectangle("blue", (160,98,40,60))
redRect = rectangle("red", (120,158,50))

greenRect.draw()
blueRect.draw()
redRect.draw()

pygame.display.update()
pygame.quit()
