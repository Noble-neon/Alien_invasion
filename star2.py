import pygame
from random import randint
import time


class Star(pygame.sprite.Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        self.image = pygame.image.load('images/star.jpg')
        self.rect = self.image.get_rect()
        self.screen = ai_game.screen

        self.random_height = randint(0, 1800)
        self.random_width = randint(0, 1800)

        self.star_width, self.star_height = self.image.get_size()

        self.y = self.rect.y

    def apear_and_disappear_stars(self):
        self.time_appearing = time.time()
        pass

    def blitme(self):
        self.screen.blit(self.image, (self.random_height, self.random_width))
