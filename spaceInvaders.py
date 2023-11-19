import random

import pygame
from bullet import Bullet
from player import Player
from enemy import Enemy, Boss
from spritesheet import spritesheet
from random import randint, choice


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
        self.enemy_spritesheet = spritesheet("assets/graphics/enemy_sheet.png")
        self.enemies = pygame.sprite.Group()
        self.spawn_timer = random.randrange(30, 120)
        self.spawn_enemies(self.window.get_width())

        # Extra setup
        self.boss = pygame.sprite.GroupSingle()
        self.boss_spawn_time = randint(400, 800)

        # Set up the bullets
        self.bullets = pygame.sprite.Group()

        # Set up backgrounds
        # background 1
        self.bg1 = pygame.image.load("assets/graphics/background/Purple/Purple_Nebula_6.png").convert()
        self.bg1 = pygame.transform.scale(self.bg1, (self.window.get_width(), self.window.get_height()))
        # background 2
        self.bg2 = pygame.image.load("assets/graphics/background/Purple/Purple_Nebula_7.png").convert()
        self.bg2 = pygame.transform.scale(self.bg2, (self.window.get_width(), self.window.get_height()))

        # setup the player
        player_sprite = Player(pygame.image.load("assets/graphics/ship1.png"), (self.window.get_width() // 2, self.window.get_height()),
                               (self.window.get_width(), self.window.get_height()))
        self.player = pygame.sprite.GroupSingle(player_sprite)

    def spawn_enemies(self, max_width):
        # TODO spawn boss in a random free slot and move it down randomly as well
        enemy_width = 70
        enemy_spacing = 50
        score_space = 180
        screen_width, screen_height = pygame.display.get_surface().get_size()
        # Compute the number of enemies that can fit on the screen
        max_enemies = (max_width - 2 *
                       enemy_spacing) // (enemy_width + enemy_spacing)
        # Compute the offset on the left side such that the enemies are centered
        offset = (max_width - (max_enemies *
                  (enemy_width + enemy_spacing) - enemy_spacing)) // 2

        # Spawn the enemies
        # Spawn random number of enemies
        k = random.randint(3, max_enemies)
        for i in range(k):
            enemy_x = i * (enemy_width + enemy_spacing) + \
                enemy_spacing + offset
            enemy_y = score_space
            k = random.randint(0,1)
            self.enemies.add(Enemy(self.enemy_spritesheet, (enemy_x, enemy_y),(screen_width, screen_height), k))

    def boss_alien_timer(self):
        self.boss_spawn_time -= 1
        screen_width, screen_height = pygame.display.get_surface().get_size()
        if self.boss_spawn_time <= 0:
            ex = Boss(screen_width, self.enemy_spritesheet, (screen_width, screen_height))
            self.boss.add(ex)
            self.boss_spawn_time = randint(400,800)

    def display_score(self):
        self.font = pygame.font.Font("assets/font/Arcade Classic.ttf", 12)
        score_surf = self.font.render(f"score: {self.score}", False, 'white')
        score_rect = score_surf.get_rect(topleft=(10, 20))
        self.window.blit(score_surf, score_rect)

    def run(self):
        back_changer = [self.bg1, self.bg2]
        bg_index = 0
        i = 0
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

            self.window.blit(back_changer[bg_index], (0, -i))
            self.window.blit(back_changer[bg_index], (0, self.window.get_height()-i))
            if i == self.window.get_height():
                bg_index += 1
                if bg_index >= len(back_changer):
                    bg_index = 0
                self.window.blit(back_changer[bg_index], (0, self.window.get_height() - i))
                i = 0
            i += 1

            self.player.update(keys, self.bullets)
            self.bullets.update()
            self.enemies.update()
            self.boss.update()

            self.boss_alien_timer()
            self.display_score()

            # check for collisions
            # check for collisions between bullets and enemies
            enemy_hits = pygame.sprite.groupcollide(self.enemies, self.bullets, True, True)
            if enemy_hits:
                for enemy in enemy_hits:
                    self.score += 100 * enemy.rank

            # check for collision between boss and bullets
            boss_hits = pygame.sprite.groupcollide(self.boss, self.bullets, True, True)
            if boss_hits:
                self.score += 10000

            # spawn new enemies if most enemies are destroyed
            if len(self.enemies) < 2:
                self.spawn_enemies(self.window.get_width())

            # check for collisions between player and enemies
            hits = pygame.sprite.groupcollide(
                self.player, self.enemies, False, False)
            if len(hits) > 0:
                running = False

            self.player.draw(self.window)
            self.bullets.draw(self.window)
            self.enemies.draw(self.window)
            self.boss.draw(self.window)

            pygame.display.update()

            # Tick the clock
            self.clock.tick(60)

        return self.score
