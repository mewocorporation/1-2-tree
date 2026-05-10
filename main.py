import pygame #as okwritethisthisisprettyimportant
import sys

pygame.init()

clock        = pygame.time.Clock()
display      = pygame.display.set_mode((1280,720))
screencenter = (pygame.display.get_window_size()[0]/2,pygame.display.get_window_size()[1]/2)
x            = 0
y            = 1

grassSize     = pygame.Surface((50,50))
grassImg      = pygame.image.load("grass.png").convert_alpha()
grassSurface  = pygame.transform.scale(grassImg, (50,50), grassSize)
playerSize    = pygame.Surface((50,50))
playerImg     = pygame.image.load("playerdown.png").convert_alpha()
playerImg.set_colorkey((0,0,0))
playerSurface = pygame.transform.scale(playerImg, (50,50), playerSize)
playerPos     = (0,0)
camPos        = (0,0)
speed         = 400

def scrGridPos(gridPositionX, gridPositionY):
    return (screencenter[x]-camPos[x]+(gridPositionX*50),
            screencenter[y]-camPos[y]+(gridPositionY*50))

while True:
    fps = clock.get_fps()
    if fps == 0:
        dt=0
    else:
        dt=1/fps
    camPos = playerPos
    display.fill((255,100,100))
    
    keys = pygame.key.get_pressed()

    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    playerPos = (playerPos[x] + ((keys[pygame.K_LEFT]*(0-speed*dt))+(keys[pygame.K_RIGHT]*speed*dt)),
                 playerPos[y] + ((keys[pygame.K_UP]  *(0-speed*dt))+(keys[pygame.K_DOWN] *speed*dt)))

    if playerPos[x] > 49*50:
        playerPos = (49*50,playerPos[y])
    if playerPos[y] > 49*50:
        playerPos = (playerPos[x],49*50)
            
    for h in range(50):
        for w in range(50):
            display.blit(grassSurface, scrGridPos(w-25,h-25))
            
    display.blit(playerSurface, screencenter)
            
    """
    display.blit(grassSurface, scrGridPos(1,-1))
    display.blit(grassSurface, scrGridPos(3,-1))
    display.blit(grassSurface, scrGridPos(0,1))
    display.blit(grassSurface, scrGridPos(1,2))
    display.blit(grassSurface, scrGridPos(2,2))
    display.blit(grassSurface, scrGridPos(3,2))
    display.blit(grassSurface, scrGridPos(4,1))
    """
    pygame.display.update()
    clock.tick(240)