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

    def __init__(self, score, max_score, func, scale_factor):
        self.score = score
        self.max_score = max_score
        self.scene = scene.Scene([sprite.Sprite(0, 0, "тест завершен.png"), sprite.Sprite(500, 400, "ваш счёт.png")], [button.Button(sprite.Sprite(500, 500, "на главную.png"), (500, 500), (500 + 200, 500 + 100), func, True)], [], (34, 177, 76), scale_factor)
        self.font = pygame.font.SysFont('couriernew', 40)
        self.text = self.font.render(str(self.score), True, (0, 0, 0))
        self.text2 = self.font.render(str(self.max_score), True, (0, 0, 0))
        self.scale(scale_factor)

    def draw(self, display):
        self.scene.draw(display)
        display.blit(self.text, (680, 420))
        display.blit(self.text2, (750, 420))

    def scale(self, scale_factor):
        if self.scene.scale_factor != scale_factor:
            self.scene.scale(scale_factor)
        pygame.transform.scale_by(self.text, scale_factor / self.scale_factor)
        pygame.transform.scale_by(self.text2, scale_factor / self.scale_factor)



    def __del__(self):
        del self.scene
        del self.max_score
        del self.text
        del self.text2
        del self.font
        gc.collect()