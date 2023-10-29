import pygame
import random
from bullet import Bullet
from player import Player
from enemy import Enemy


def spawn_enemies(enemies, max_width):
    enemy_width, enemy_height = Enemy.get_dimensions()
    enemy_spacing = 10
    screen_width, screen_height = pygame.display.get_surface().get_size()
    # Compute the number of enemies that can fit on the screen
    max_enemies = (max_width - 2 * enemy_spacing) // (enemy_width + enemy_spacing)
    # Compute the offset on the left side such that the enemies are centered
    offset = (max_width - (max_enemies * (enemy_width + enemy_spacing ) - enemy_spacing)) // 2

    # Spawn the enemies
    for i in range(max_enemies):
        enemy_x = i * (enemy_width + enemy_spacing) + enemy_spacing + offset
        enemy_y = 0
        enemies.add(Enemy((enemy_x, enemy_y), (screen_width, screen_height)))


# Initialize pygame
pygame.init()

# Set up the game window
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Invaders")

# Set up the game clock
clock = pygame.time.Clock()

# Set up the enemies

# Spawn the enemies
enemies = pygame.sprite.Group()
spawn_enemies(enemies, WINDOW_WIDTH)

# Set up the bullets
bullets = pygame.sprite.Group()

# setup the player
player_sprite = Player((WINDOW_WIDTH // 2, WINDOW_HEIGHT), (WINDOW_WIDTH, WINDOW_HEIGHT))  
player = pygame.sprite.GroupSingle(player_sprite)

# Set up the game loop
running = True
while running:
    # clear the screen
    window.fill((0, 0, 0))  

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    player.update(bullets)
    bullets.update()
    enemies.update()

    # check for collisions
    # check for collisions between bullets and enemies
    hits = pygame.sprite.groupcollide(bullets, enemies, True, True)
    """
    TODO: give enemies health and make them die after a certain number of hits
    TODO: destroy enemies and player with explosions
    TODO: Add code to update the score when an enemy is destroyed
    """
    # spawn new enemies if most enemies are destroyed
    if len(enemies) < 3:
        spawn_enemies(enemies, WINDOW_WIDTH)
    
    # check for collisions between player and enemies
    hits = pygame.sprite.spritecollide(player_sprite, enemies, False)
    if len(hits) > 0:
        running = False

    

    player.draw(window)
    bullets.draw(window)
    enemies.draw(window)
    pygame.display.update()

    # Tick the clock
    clock.tick(60)

# Quit pygame
pygame.quit()
