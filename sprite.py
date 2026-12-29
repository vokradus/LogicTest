import pygame
import gc
import sys
import pathlib

class Sprite:
    x, y = 0, 0
    path = ""
    img = None
    scale_factor = 1
    link_type = "None"
    display = None

    slots = ()

    def __init__(self, x, y, path, display, link_type="None"):
        self.x = x
        self.y = y
        self.path = path
        if getattr(sys, 'frozen', False):
            self.img = pygame.image.load(path)
        else:
            self.img = pygame.image.load(path)
        self.scale_factor = 1
        self.display = display
        self.link_to(link_type)

    def draw(self, display):
        display.blit(self.img, (self.x, self.y))

    def scale(self, scale_factor):
        self.img = pygame.transform.scale(self.img, (self.img.get_width() * scale_factor / self.scale_factor, self.img.get_height() * scale_factor / self.scale_factor))
        self.scale_factor = scale_factor

    def link_to(self, link_type):
        display = self.display
        if link_type == "left_bottom":
            rect = self.img.get_rect(bottomleft=(0, display.get_height()))
            self.x = rect.x
            self.y = rect.y
        elif link_type == "right_bottom":
            rect = self.img.get_rect(bottomright=(display.get_width(), display.get_height()))
            self.x = rect.x
            self.y = rect.y
        elif link_type == "left_top":
            rect = self.img.get_rect(topleft=(0, 0))
            self.x = rect.x
            self.y = rect.y
        elif link_type == "right_top":
            rect = self.img.get_rect(topright=(display.get_width(), 0))
            self.x = rect.x
            self.y = rect.y
        elif link_type == "center_x":
            rect = self.img.get_rect(center=(display.get_width() // 2, self.img.get_rect(topleft=(self.x, self.y)).center[1]))
            self.x = rect.x
            self.y = rect.y
        elif link_type == "center_y":
            rect = self.img.get_rect(center=(self.img.get_rect(topleft=(self.x, self.y)).center[0], display.get_height() // 2))
            self.x = rect.x
            self.y = rect.y
        self.link_type = link_type

    def __del__(self):
        del self.img
        del self.path
        del self.x
        del self.y
        gc.collect()