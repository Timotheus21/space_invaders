import pygame
from pygame.locals import *


# Screen to load highscores
# loads and displays 5 top scores with names
class ScoreScreen:
    FONT_SIZE = 36
    font = pygame.font.Font("assets/font/Arcade Classic.ttf", FONT_SIZE)
    background_image = pygame.image.load(
        "assets/graphics/Space Sprites/Space_1.png")

    def __init__(self, window):
        self.window = window
        self.background_image = pygame.transform.scale(
            self.background_image, (window.get_width(), window.get_height()))
        #self.sound.play()

    def run(self):
        # set initial font size and position
        font_size = 12
        font_pos = (self.window.get_width() // 2, self.window.get_height() // 2)

        pass
