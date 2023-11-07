import pygame
class Enemy(pygame.sprite.Sprite):
    def __init__(self, image, rank, pos, constraints):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.bottomleft = pos
        self.constraints = constraints
        self.speed = 1
        self.rank = rank

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > self.constraints[1]:
            self.kill()

    def get_position(self):
        return (self.rect.x, self.rect.y)
