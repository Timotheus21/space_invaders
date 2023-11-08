import random

import pygame
from bullet import Bullet
from player import Player
from enemy import Enemy
from spritesheet import spritesheet
from random import randint


class SpaceInvaders(object):
    # Set up the game window
    def __init__(self, window):
        self.window = window

        self.window = pygame.display.set_mode(
            (self.window.get_width(), self.window.get_height()))
        pygame.display.set_caption("Space Invaders")

        # Set up the game clock
        self.clock = pygame.time.Clock()

        # Set up the score
        self.score = 0
        self.font = pygame.font.Font("assets/font/Arcade Classic.ttf", 20)

        # Set up the enemies
        self.enemies = pygame.sprite.Group()
        self.spawn_enemies(self.window.get_width())

        # Set up the bullets
        self.bullets = pygame.sprite.Group()

        # setup the player
        player_sprite = Player(pygame.image.load("assets/graphics/ship1.png"), (self.window.get_width() // 2, self.window.get_height()),
                               (self.window.get_width(), self.window.get_height()))
        self.player = pygame.sprite.GroupSingle(player_sprite)

    def spawn_enemies(self, max_width):
        enemmy_spritesheet = spritesheet("assets/graphics/enemy_sheet.png")
        enemy_image_1 = enemmy_spritesheet.image_at((993, 7, 209, 232), -1)
        enemy_image_2 = enemmy_spritesheet.image_at((1300, 7, 300, 232), -1)
        # scale the imgae to 1/3 of its original size
        enemy_image_1 = pygame.transform.scale(enemy_image_1, (70, 70))
        enemy_image_2 = pygame.transform.scale(enemy_image_2, (70, 70))

        enemy_width = enemy_image_1.get_width()
        enemy_height = enemy_image_1.get_height()
        enemy_spacing = 10
        screen_width, screen_height = pygame.display.get_surface().get_size()
        # Compute the number of enemies that can fit on the screen
        max_enemies = (max_width - 2 *
                       enemy_spacing) // (enemy_width + enemy_spacing)
        # Compute the offset on the left side such that the enemies are centered
        offset = (max_width - (max_enemies *
                  (enemy_width + enemy_spacing) - enemy_spacing)) // 2

        # Spawn the enemies
        for i in range(max_enemies):
            enemy_x = i * (enemy_width + enemy_spacing) + \
                enemy_spacing + offset
            enemy_y = 0
            k = random.randint(0,1)
            if k:
                self.enemies.add(Enemy(enemy_image_2, k+1,(enemy_x, enemy_y),
                                   (screen_width, screen_height)))
            else:
                self.enemies.add(Enemy(enemy_image_1, k+1, (enemy_x, enemy_y),
                                   (screen_width, screen_height)))

    def display_score(self):
        score_surf = self.font.render(f"score: {self.score}", False, 'white')
        score_rect = score_surf.get_rect(topleft=(10, 20))
        self.window.blit(score_surf, score_rect)

    def run(self):

        # Set up the game loop
        running = True
        while running:
            # clear the screen
            self.window.fill((0, 0, 0))

            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                running = False

            self.player.update(keys, self.bullets)
            self.bullets.update()
            self.enemies.update()
            self.display_score()

            # check for collisions
            # check for collisions between bullets and enemies

            enemy_hits = pygame.sprite.groupcollide(self.enemies, self.bullets, True, True)
            if enemy_hits:
                for enemy in enemy_hits:
                    self.score += 100 * enemy.rank

            # spawn new enemies if most enemies are destroyed
            if len(self.enemies) < 3:
                self.spawn_enemies(self.window.get_width())

            # check for collisions between player and enemies
            hits = pygame.sprite.groupcollide(
                self.player, self.enemies, False, False)
            if len(hits) > 0:
                running = False

            self.player.draw(self.window)
            self.bullets.draw(self.window)
            self.enemies.draw(self.window)
            pygame.display.update()

            # Tick the clock
            self.clock.tick(60)

        #self.score = 'TBD'
        return self.score
