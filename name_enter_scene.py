import pygame
import screeninfo
import button
import sprite
import text_enter_field
import scene

class NameEnterScene:
    scene = None
    text_enter_field = None
    save_to = None
    func = None
    scale_factor = 1

    def __init__(self, save_to, font, scale_factor, display):
        self.save_to = save_to
        self.font = font
        self.scene = scene.Scene([sprite.Sprite(0, 0, "Введите имя.png", display)], [button.Button(sprite.Sprite(screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2, "Далее.png", display), (screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2), (screeninfo.get_monitors()[0].width / 2 + 100, screeninfo.get_monitors()[0].height / 2 + 100), self.save, True)], [], (34, 177, 76), scale_factor)
        self.text_enter_field = text_enter_field.TextEnterField(screeninfo.get_monitors()[0].width / 2 - 250, screeninfo.get_monitors()[0].height / 2 + 250, font, display)
        self.scale(scale_factor)

    def save(self):
        self.save_to(self.text_enter_field.text)

    def draw(self, display):
        self.scene.draw(display)
        self.text_enter_field.draw(display)

    def scale(self, scale_factor):
        if self.scene.scale_factor != scale_factor:
            self.scene.scale(scale_factor)
        self.text_enter_field.scale(scale_factor)
        self.scale_factor = scale_factor