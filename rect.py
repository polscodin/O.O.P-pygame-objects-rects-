import pygame

pygame.init()

WIDTH = 600
HEIGTH = 600

screen=pygame.display.set_mode((WIDTH,HEIGTH))

class Rect:
    def __init__(self,x,y,width,length,color,):
        self.x = x
        self.y = y
        self.length = length
        self.width = width
        self.color = color
        self.dim = (self.x,self.y,self.width,self.length)
        self.screen = screen
    
    def draw(self):
        pygame.draw.rect(self.screen,self.color,self.dim)

blue_rect = Rect(100,100,100,200,"blue")
red_rect = Rect(180,180,100,200,"red")
green_rect = Rect(260,260,100,200,"green")
yellow_rect = Rect(340,340,100,200,"yellow")

    

    


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    screen.fill("white")
    blue_rect.draw()
    red_rect.draw()
    green_rect.draw()
    yellow_rect.draw()
    pygame.display.update()