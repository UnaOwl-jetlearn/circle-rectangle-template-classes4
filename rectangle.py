import pygame
# Initialising pygame libray 
pygame.init()
# screen size
screen = pygame.display.set_mode((500,500))
# Runs the window
run = True

while run:
    # Capturing what event is being generated
    for i in pygame.event.get():
        # Makes the window close when X is pressed
        if i.type == pygame.QUIT:
            run = False

    # Draws a rectangle
    pygame.draw.rect(screen, "red", pygame.Rect(100,100,200,50))
    # Updates screen
    pygame.display.update()