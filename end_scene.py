import gc
import button
import scene
import sprite
import pygame


def func_null():
    return 0


class EndScene:
    score = 0
    max_score = 0
    scene = None
    font = None
    text = None
    text2 = None
    scale_factor = 1

    slots = ()

    def __init__(self, score, max_score, func, scale_factor, display):
        self.score = score
        self.max_score = max_score
        self.scene = scene.Scene([sprite.Sprite(0, 0, "тест завершен.png", display), sprite.Sprite(500, 400, "ваш счёт.png", display)], [button.Button(sprite.Sprite(500, 500, "на главную.png", display), (500, 500), (500 + 200, 500 + 100), func, True)], [], (34, 177, 76), scale_factor)
        self.font = pygame.font.SysFont('couriernew', 40)
        self.text = self.font.render(str(self.score), True, (0, 0, 0))
        self.text2 = self.font.render(str(self.max_score), True, (0, 0, 0))
        self.scale(scale_factor)
        self.scene.buttons[0].link_to("center_x")
        self.scene.sprites[1].link_to("center_x")

    def draw(self, display):
        self.scene.draw(display)
        display.blit(self.text, (self.scene.sprites[1].x + 174 * self.scale_factor, self.scene.sprites[1].y + 15 * self.scale_factor))
        display.blit(self.text2, (self.scene.sprites[1].x + 267 * self.scale_factor, self.scene.sprites[1].y + 15 * self.scale_factor))

    def scale(self, scale_factor):
        if self.scene.scale_factor != scale_factor:
            self.scene.scale(scale_factor)
        self.text = pygame.transform.scale(self.text, (self.text.get_width() * scale_factor / self.scale_factor, self.text.get_height() * scale_factor / self.scale_factor))
        self.text2 = pygame.transform.scale(self.text2, (self.text2.get_width() * scale_factor / self.scale_factor, self.text2.get_height() * scale_factor / self.scale_factor))
        self.scale_factor = scale_factor



    def __del__(self):
        del self.scene
        del self.max_score
        del self.text
        del self.text2
        del self.font
        gc.collect()