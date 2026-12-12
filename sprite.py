import pygame
import gc
import sys
import pathlib

class Sprite:
    x, y = 0, 0
    path = ""
    img = None

    slots = ()

    def __init__(self, x, y, path):
        self.x = x
        self.y = y
        self.path = path
        if getattr(sys, 'frozen', False):
            self.img = pygame.image.load(path)
        else:
            self.img = pygame.image.load(path)

    def draw(self, display):
        display.blit(self.img, (self.x, self.y))

    def __del__(self):
        del self.img
        del self.path
        del self.x
        del self.y
        gc.collect()