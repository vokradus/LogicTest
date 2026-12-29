import pygame
import sprite
import button
import os
import sys

class TextEnterField:
    field = None
    text = ""
    prev_text = ""
    text_img = None
    active = False
    font = None
    x = 0
    y = 0
    scale_factor = 1

    def __init__(self, x, y, font, display):
        self.x = x
        self.y = y
        self.field = button.Button(sprite.Sprite(x, y, "field.png", display), (x, y), (x + 500, y + 100), self.activate, True)
        self.font = font
        self.text_img = font.render(self.text, True, (0, 0, 0))
        self.scale_factor = 1

    def activate(self):
        self.active = not self.active
        print(1)
        if self.active:
            pygame.key.start_text_input()
        else:
            pygame.key.stop_text_input()

    def draw(self, display):
        self.field.draw(display)
        self.field.check()
        self.field.check_unpressed()
        if self.active:
            for event in pygame.event.get():
                if event.type == pygame.TEXTINPUT:
                    self.text += event.text
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):

                    pygame.quit()
                    for file in os.listdir(f'{os.getcwd()}/level'):
                        os.remove(f'{os.getcwd()}/level/{file}')
                    for file in os.listdir(f'{os.getcwd()}/test'):
                        os.remove(f'{os.getcwd()}/test/{file}')
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
                    self.text = self.text[:-1]
        if self.text != self.prev_text:
            self.text_img = self.font.render(self.text, True, (0, 0, 0))
            self.text_img = pygame.transform.scale(self.text_img, (self.text_img.get_width() * self.scale_factor, self.text_img.get_height() * self.scale_factor))
        if self.text != "":
            display.blit(self.text_img, (self.x + 50, self.y + 35))

    def scale(self, scale_factor):
        self.field.scale(scale_factor / self.scale_factor)
        self.text_img = pygame.transform.scale(self.text_img, (self.text_img.get_width() * scale_factor / self.scale_factor, self.text_img.get_height() * scale_factor / self.scale_factor))
        self.scale_factor = scale_factor

