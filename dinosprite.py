import pygame
from sys import exit
from random import randint

pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption("JUMP - Sprite Version")

# Fonts
score_font = pygame.font.Font(None, 50)
gameover_font = pygame.font.Font(None, 60)

# Clock
clock = pygame.time.Clock()

# Background
ground = pygame.Surface((800, 50))
ground.fill('White')
background = pygame.Surface((800, 350))
background.fill('Black')

# Game state
score = 0
is_active = True


# -------- SPRITES --------
class Dino(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        dino1 = pygame.image.load('assets/dino1.png')
        dino2 = pygame.image.load('assets/dino2.png')
        self.frames = [dino1, dino2]
        self.index = 0
        self.image = self.frames[self.index]
        self.rect = self.image.get_rect(midbottom=(40, 350))

        self.gravity = 0

    def update(self):
        # Apply gravity
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= 350:
            self.rect.bottom = 350

        # Animation
        self.index += 0.1
        self.image = self.frames[int(self.index) % len(self.frames)]

    def jump(self):
        if self.rect.bottom >= 350:
            self.gravity = -25


class Bird(pygame.sprite.Sprite):
    def __init__(self, x):
        super().__init__()
        bird1 = pygame.image.load('assets/bird1.png')
        bird2 = pygame.image.load('assets/bird1.png')  # same image in your code
        self.frames = [bird1, bird2]
        self.index = 0
        self.image = self.frames[self.index]
        self.rect = self.image.get_rect(midbottom=(x, 350))

    def update(self):
        # Movement
        self.rect.x -= 5
        if self.rect.right < 0:
            self.kill()

        # Animation
        self.index = 1 if self.index == 0 else 0
        self.image = self.frames[self.index]


# -------- GROUPS --------
dino_group = pygame.sprite.GroupSingle()
dino_group.add(Dino())

obstacle_group = pygame.sprite.Group()


# -------- TIMERS --------
OBSTACLE_TIMER = pygame.USEREVENT + 1
pygame.time.set_timer(OBSTACLE_TIMER, 2000)

ANIMATION_TIMER = pygame.USEREVENT + 2
pygame.time.set_timer(ANIMATION_TIMER, 500)


# -------- RESET FUNCTION --------
def reset():
    global score, is_active, obstacle_group, dino_group
    score = 0
    is_active = True
    obstacle_group.empty()
    dino_group.empty()
    dino_group.add(Dino())


# -------- MAIN GAME LOOP --------
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if is_active:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                dino_group.sprite.jump()

            if event.type == OBSTACLE_TIMER:
                obstacle_group.add(Bird(randint(900, 1200)))

        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                reset()

    if is_active:
        screen.blit(background, (0, 0))
        screen.blit(ground, (0, 350))

        # Update
        dino_group.update()
        obstacle_group.update()

        # Draw
        dino_group.draw(screen)
        obstacle_group.draw(screen)

        # Collision
        if pygame.sprite.spritecollide(dino_group.sprite, obstacle_group, False):
            is_active = False

        # Score
        score += 0.01  # increase slowly
        score_surf = score_font.render(f"Score: {int(score)}", False, 'White')
        screen.blit(score_surf, (300, 20))

    else:
        screen.blit(background, (0, 0))
        gameover_surf = gameover_font.render("Game Over", False, 'White')
        screen.blit(gameover_surf, (300, 20))

    pygame.display.update()
    clock.tick(60)
