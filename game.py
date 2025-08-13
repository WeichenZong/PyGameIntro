import pygame
from sys import exit
from random import randint
pygame.init()
screen = pygame.display.set_mode((800,400))
pygame.display.set_caption("JUMP")
score_font = pygame.font.Font(None,50)
score = 0
score_surf = score_font.render(str(score),False,'White')
gameover = score_font.render("Game Over",False,'White')
ground = pygame.Surface((800,50))
ground.fill('White')
background = pygame.Surface((800,350))
background.fill('Black')
dino1 = pygame.image.load('assets/dino1.png')
dino2 = pygame.image.load('assets/dino2.png')
dino_list = [dino1,dino2]
dino_index = 0
dino = dino_list[0]
dino_rect = dino.get_rect(midbottom = (40,350))
bird1 = pygame.image.load('assets/bird1.png')
bird2 = pygame.image.load('assets/bird1.png')
bird_list = [bird1,bird2]
bird_index = 0
bird = bird_list[0]
bird_rect = bird.get_rect(midbottom=(800,350))
gravity = 7
clock = pygame.time.Clock()
is_active = True
obstacles = []
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer,2000)

anime_timer = pygame.USEREVENT + 2
pygame.time.set_timer(anime_timer,500)
def reset():
    global score, is_active,obstacles
    obstacles = []
    dino_rect.midbottom = (40,350)
    score = 0
    is_active = True
def obstacle_move(obstacles):
    global score
    if obstacles:
        for ob in obstacles[:]:
            ob.x -= 5
            screen.blit(bird, ob)
            if ob.right <= 0:
                obstacles.remove(ob)
                score += 1
        return obstacles
    else:
        return []
def collision():
    for ob in obstacles:
        if dino_rect.colliderect(ob):
            return True
def player_move():
    global dino, dino_index
    dino_index+=0.1
    dino = dino_list[int(dino_index)%len(dino_list)]
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if is_active:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and dino_rect.bottom>=350:
                    gravity = -25
            if event.type == obstacle_timer:
                obstacles.append(bird.get_rect(midbottom=(randint(900,1200),350)))
            if event.type == anime_timer:
                bird_index = 1 if not bird_index else 0
                bird = bird_list[bird_index]
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    reset()
    is_active = not collision()
    if not is_active:
        screen.blit(background,(0,0))
        screen.blit(gameover,(300,20))
    else:
        screen.blit(ground,(0,350))
        screen.blit(background,(0,0))
        score_surf = score_font.render(str(score), False, 'White')
        screen.blit(score_surf,(300,20))

        screen.blit(score_surf,(300,20))
        
        
        gravity +=1 
        dino_rect.y += gravity
        if dino_rect.bottom>=350: dino_rect.bottom =350
        player_move()
        screen.blit(dino,dino_rect)
        obstacle_move(obstacles)
        
    pygame.display.update()
    clock.tick(60)      