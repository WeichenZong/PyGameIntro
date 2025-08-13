import pygame
from sys import exit
pygame.init()
pygame.display.set_caption("StupidGame")
screen = pygame.display.set_mode((800,400))
dino = pygame.image.load('assets/dino1.png')
dino_rect = dino.get_rect(midbottom = (100,350))
ground = pygame.Surface((800,50))
bird = pygame.image.load('assets/bird1.png')
bird_rect = bird.get_rect(bottomright = (800,350))
ground.fill('White')
background = pygame.Surface((800,350))
background.fill('Black')
font = pygame.font.Font(None,50)
gameover = font.render("Game Over",False,"White")
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    if dino_rect.colliderect(bird_rect):
        screen.blit(gameover,(350,20))
    else:
        screen.blit(background,(0,0))        
        screen.blit(dino,dino_rect)
        screen.blit(ground,(0,350))
        screen.blit(bird,bird_rect)
        
        bird_rect.right -= 5
        if bird_rect.right <= 0:
            bird_rect.right = 800

    pygame.display.update()
    clock.tick(60)