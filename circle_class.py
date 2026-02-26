import pygame
pygame.init()
screen = pygame.display.set_mode((500,500))
run = True

class Circle():
    def __init__ (self, radius,color,pos,width,):
        self.radius=radius
        self.color=color
        self.pos=pos
        self.width=width
        self.screen=screen
    
    def Draw(self):
        pygame.draw.circle(self.screen, self.color, self.pos, self.radius, self.width)

blue_circle = Circle(50,"blue",(100,100),7,)
red_circle = Circle(40,"red",(200,100),0 )

while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False

    screen.fill("yellow")
    blue_circle.Draw()
    red_circle.Draw()
    pygame.display.update()