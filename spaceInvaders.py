import pygame
from bullet import Bullet
from player import Player
from enemy import Enemy
from spritesheet import spritesheet


class SpaceInvaders(object):
    # Set up the game window
    def __init__(self, window):
        self.window = window

        self.window = pygame.display.set_mode(
            (self.window.get_width(), self.window.get_height()))
        pygame.display.set_caption("Space Invaders")

        # Set up the game clock
        self.clock = pygame.time.Clock()

        # load the enemies
        enemmy_spritesheet = spritesheet("assets/graphics/enemy_sheet.png")
        enemy_image = enemmy_spritesheet.image_at((993, 7, 209, 232), -1)
        # scale the imgae to 1/3 of its original size
        self.enemy_image = pygame.transform.scale(enemy_image, (70, 70))

        # Spawn the enemies
        self.enemies = pygame.sprite.Group()
        self.spawn_enemies(self.enemy_image, self.window.get_width())

        # Set up the bullets
        self.bullets = pygame.sprite.Group()

        # setup the player
        player_sprite = Player(pygame.image.load("assets/graphics/ship1.png"), (self.window.get_width() // 2, self.window.get_height()),
                               (self.window.get_width(), self.window.get_height()))
        self.player = pygame.sprite.GroupSingle(player_sprite)

    def spawn_enemies(self, image, max_width):
        enemy_width = image.get_width()
        enemy_height = image.get_height()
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
            self.enemies.add(Enemy(image, (enemy_x, enemy_y),
                                   (screen_width, screen_height)))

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

            # check for collisions
            # check for collisions between bullets and enemies
            hits = pygame.sprite.groupcollide(
                self.bullets, self.enemies, True, True)

            # spawn new enemies if most enemies are destroyed
            if len(self.enemies) < 3:
                self.spawn_enemies(
                    self.enemy_image, self.window.get_width())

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

        self.score = 'TBD'
        return self.score
