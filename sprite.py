import pygame
import gc
import sys
import pathlib

class Sprite:
    x, y = 0, 0
    path = ""
    img = None
    scale_factor = 1

    slots = ()

    def __init__(self, x, y, path):
        self.x = x
        self.y = y
        self.path = path
        if getattr(sys, 'frozen', False):
            self.img = pygame.image.load(path)
        else:
            self.img = pygame.image.load(path)
        self.scale_factor = 1

    def draw(self, display):
        display.blit(self.img, (self.x, self.y))

    def scale(self, scale_factor):
        pygame.transform.scale_by(self.img, scale_factor / self.scale_factor)
        self.scale_factor = scale_factor

    def __del__(self):
        del self.img
        del self.path
        del self.x
        del self.y
        gc.collect()