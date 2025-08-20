import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird (Rectangles Only)")

# Clock
clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
RED = (255, 50, 50)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# Bird setup
bird_x, bird_y = 80, HEIGHT // 2
bird_width, bird_height = 30, 30
bird_vel = 0
gravity = 0.5
jump_strength = -9

# Pipe setup
pipe_width = 60
pipe_gap = 150
pipe_speed = 3
pipes = []  # each element is (top_rect, bottom_rect)
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1500)

# Score
score = 0
font = pygame.font.Font(None, 48)

def draw_bird(x, y):
    pygame.draw.rect(screen, RED, (x, y, bird_width, bird_height))

def create_pipe():
    gap_y = random.randint(100, HEIGHT - 100 - pipe_gap)
    top_rect = pygame.Rect(WIDTH, 0, pipe_width, gap_y)
    bottom_rect = pygame.Rect(WIDTH, gap_y + pipe_gap, pipe_width, HEIGHT - (gap_y + pipe_gap))
    return (top_rect, bottom_rect)

def move_pipes(pipes):
    moved = []
    for top, bottom in pipes:
        top.x -= pipe_speed
        bottom.x -= pipe_speed
        if top.right > 0:  # keep only visible pipes
            moved.append((top, bottom))
    return moved

def draw_pipes(pipes):
    for top, bottom in pipes:
        pygame.draw.rect(screen, GREEN, top)
        pygame.draw.rect(screen, GREEN, bottom)

def check_collision(pipes, bird_rect):
    if bird_rect.top <= 0 or bird_rect.bottom >= HEIGHT:
        return True
    for top, bottom in pipes:
        if bird_rect.colliderect(top) or bird_rect.colliderect(bottom):
            return True
    return False

# Game loop
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_vel = jump_strength
        if event.type == SPAWNPIPE:
            pipes.append(create_pipe())

    # Bird physics
    bird_vel += gravity
    bird_y += bird_vel
    bird_rect = pygame.Rect(bird_x, bird_y, bird_width, bird_height)

    # Pipe movement
    pipes = move_pipes(pipes)

    # Scoring
    for top, bottom in pipes:
        if top.centerx == bird_x:  
            score += 1

    # Collision
    if check_collision(pipes, bird_rect):
        running = False

    # Draw everything
    draw_bird(bird_x, bird_y)
    draw_pipes(pipes)
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
