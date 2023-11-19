import pygame
from spritesheet import spritesheet


class Enemy(pygame.sprite.Sprite):
    def __init__(self, enemy_spritesheet, pos, constraints, rank = 0):
        super().__init__()
        if rank == 1:
            enemy_image = enemy_spritesheet.image_at((1300, 7, 300, 232), -1)
        if rank == 0:
            enemy_image = enemy_spritesheet.image_at((992, 7, 215, 232), -1)

        # scale the image to 1/3 of its original size
        self.image = pygame.transform.scale(enemy_image, (70, 70))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = pos
        self.constraints = constraints
        self.speed_y = 0.5
        self.speed_x = 1
        self.rank = rank + 1

    def update(self):
        self.rect.y += self.speed_y
        if self.rect.right >= self.constraints[0] or self.rect.left <= 0:
            self.speed_x *= -1
        self.rect.x += self.speed_x

        if self.rect.top > self.constraints[1]:
            self.kill()

    def get_position(self):
        return (self.rect.x, self.rect.y)


class Boss(pygame.sprite.Sprite):
    def __init__(self, screen_width, enemy_spritesheet, constraints):
        super().__init__()
        enemy_image = enemy_spritesheet.image_at((1700, 7, 330, 232), -1)
        self.image = pygame.transform.scale(enemy_image, (70, 70))
        self.constraints = constraints
        self.rect = self.image.get_rect(topleft=(screen_width/2, 50))
        self.speed = 1

    def update(self):
        # here boss should move in the next free slot in the row
        self.rect.y += self.speed
        if self.rect.top > self.constraints[1]:
            self.kill()
