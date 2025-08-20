import pygame
from sys import exit
from random import randint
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
score =0
obstacles=[]
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer,1500)
clock = pygame.time.Clock()
gravity = 5
is_active = True
def birdMovement(obstacles):
    global score
    for ob in obstacles[:]:
        ob.x-=5
        screen.blit(bird,ob)
        if ob.right <=0:
            obstacles.remove(ob)
            score +=1
def collision():
    global is_active
    for ob in obstacles:
        if dino_rect.colliderect(ob):
            is_active = False
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and dino_rect.bottom>=350:
                gravity = -25
        if event.type == obstacle_timer:
            obstacles.append(bird.get_rect(bottomleft = (randint(800,1400),350)))
    if not is_active:
        screen.blit(background,(0,0))
        screen.blit(gameover,(350,20))
        
    else:
        screen.blit(background,(0,0))
        gravity+=1
        dino_rect.bottom += gravity
        if dino_rect.bottom>=350:
               dino_rect.bottom =350    
        screen.blit(dino,dino_rect)
        screen.blit(ground,(0,350))
        birdMovement(obstacles)
        score_display = font.render(str(score),False,"White")
        screen.blit(score_display,(380,20))
        collision()

    pygame.display.update()
    clock.tick(60)