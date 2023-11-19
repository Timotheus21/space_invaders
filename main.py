import pygame
pygame.init()

from gameOverScreen import GameOverScreen
from spaceInvaders import SpaceInvaders
from startScreen import StartScreen
from ScoreScreen import ScoreScreen
# initialize pygame


WINDOW_WIDTH = 800
WINDOW_HEIGHT = 700


# Set up the game window
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Invaders")

playing = True
highscore = False

while playing:
    # run the start screen
    startscreen = StartScreen(window)
    username = startscreen.run()
    scorescreen = ScoreScreen(window)

    if highscore:
        scorescreen.run()

    if username == '':
        playing = False
    else:
        # run the game if username is not empty string
        spaceInvaders = SpaceInvaders(window)
        player_score = spaceInvaders.run()
        gameOverScreen = GameOverScreen(window, username, player_score)
        next_action = gameOverScreen.run()
        if next_action == 'quit':
            playing = False
        else:
            # play again
            pass

# here we still have some time to do some clean up before we quit

# Quit pygame
pygame.quit()
