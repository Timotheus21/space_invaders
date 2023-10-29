import pygame

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, constraints):
        super().__init__()
        self.image = pygame.image.load("ship (4).png")
        self.width = self.image.get_width() // 3
        self.height = self.image.get_height() // 3
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.bottomleft = pos
        self.constraints = constraints
        self.speed = 1

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > self.constraints[1]:
            self.kill()

    @classmethod
    def get_dimensions(cls):
        image = pygame.image.load("ship (4).png")
        width = image.get_width() // 3
        height = image.get_height() // 3
        return (width, height)

    def get_position(self):
        return (self.rect.x, self.rect.y)

