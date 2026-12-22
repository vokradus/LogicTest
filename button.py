import gc
import pygame.cursors
import sprite


def func_null():
    return 0


class Button:
    sprite = None
    left_bottom = (0, 0)
    right_up = (0, 0)
    func = None
    pushed = False
    is_clickable = False
    scale_factor = 1

    slots = ()

    def __init__(self, sprite, left_bottom, right_up, func, is_clickable):
        self.sprite = sprite
        self.func = func
        self.right_up = right_up
        self.left_bottom = left_bottom
        self.is_clickable = is_clickable
        self.scale_factor = 1

    def check(self):
        if self.left_bottom[0] <= pygame.mouse.get_pos()[0] <= self.right_up[0] and self.left_bottom[1] <= \
                pygame.mouse.get_pos()[1] <= self.right_up[1] and pygame.mouse.get_pressed()[0] and self.pushed or not self.is_clickable:
            self.func()
            self.pushed = False

    def check_unpressed(self):
        if self.left_bottom[0] <= pygame.mouse.get_pos()[0] <= self.right_up[0] and self.left_bottom[1] <= \
                pygame.mouse.get_pos()[1] <= self.right_up[1] and not pygame.mouse.get_pressed()[0]:
            self.pushed = True

    def draw(self, display):
        self.sprite.draw(display)

    def scale(self, scale_factor):
        self.sprite.scale(scale_factor)
        self.right_up = (self.sprite.x + (self.right_up[0] - self.sprite.x) / self.scale_factor * scale_factor, self.sprite.y + (self.right_up[1] - self.sprite.y) / self.scale_factor * scale_factor)
        self.scale_factor = scale_factor

    def __del__(self):
        del self.sprite
        del self.func
        del self.right_up
        del self.left_bottom
        del self.is_clickable
        gc.collect()
