import pygame
import sys

pygame.init()

# Screen setup
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mini Mario Demo")

# Clock
clock = pygame.time.Clock()
FPS = 60

# Map setup
TILE_SIZE = 50
level_map = [
    "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
    "X                                      X",
    "X                                      X",
    "X     XXXX                             X",
    "X                                      X",
    "X                  XXXX                X",
    "X                                      X",
    "X    P                                 X",
    "X      XXXX                            X",
    "X                                      X",
    "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
]

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
BROWN = (139, 69, 19)

# Classes
class Block(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill(BROWN)
        self.rect = self.image.get_rect(topleft=(x, y))

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 50))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.vel_y = 0
        self.on_ground = False

    def update(self, tiles):
        keys = pygame.key.get_pressed()

        dx = 0
        if keys[pygame.K_LEFT]:
            dx = -5
        if keys[pygame.K_RIGHT]:
            dx = 5

        # Gravity
        self.vel_y += 0.5
        if self.vel_y > 10:
            self.vel_y = 10
        dy = self.vel_y

        # Jump
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = -10

        # Collision check
        self.on_ground = False
        for tile in tiles:
            # X collision
            if tile.rect.colliderect(self.rect.x + dx, self.rect.y, self.rect.width, self.rect.height):
                dx = 0
            # Y collision
            if tile.rect.colliderect(self.rect.x, self.rect.y + dy, self.rect.width, self.rect.height):
                if self.vel_y > 0:  # falling
                    dy = tile.rect.top - self.rect.bottom
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:  # jumping
                    dy = tile.rect.bottom - self.rect.top
                    self.vel_y = 0

        # Move player
        self.rect.x += dx
        self.rect.y += dy

# Create sprites
player = None
tiles = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

for row_index, row in enumerate(level_map):
    for col_index, cell in enumerate(row):
        x = col_index * TILE_SIZE
        y = row_index * TILE_SIZE
        if cell == "X":
            block = Block(x, y)
            tiles.add(block)
            all_sprites.add(block)
        elif cell == "P":
            player = Player(x, y)
            all_sprites.add(player)

# Camera offset
scroll_x = 0

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Update player
    player.update(tiles)

    # Camera follows player
    scroll_x = -player.rect.x + SCREEN_WIDTH // 2

    # Draw background
    screen.fill(WHITE)

    # Draw tiles
    for tile in tiles:
        screen.blit(tile.image, (tile.rect.x + scroll_x, tile.rect.y))

    # Draw player
    screen.blit(player.image, (player.rect.x + scroll_x, player.rect.y))

    pygame.display.flip()
    clock.tick(FPS)
