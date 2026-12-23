import gc
import button
import sprite


class TextField:
    field = None
    current_value = False
    zero_sprite = None
    one_sprite = None

    slots = ()

    def __init__(self, x, y, display):
        self.field = button.Button(sprite.Sprite(x, y, "ячейка.png", display), (x, y), (x + 50, y + 50), self.swap_value, True)
        self.zero_sprite = sprite.Sprite(x + 10, y + 10, "0.png", display)
        self.one_sprite = sprite.Sprite(x + 10, y + 10, "1.png", display)

    def swap_value(self):
        self.current_value = not self.current_value

    def draw(self, display):
        self.field.draw(display)
        if self.current_value:
            self.one_sprite.draw(display)
        else:
            self.zero_sprite.draw(display)
        self.field.check()
        self.field.check_unpressed()

    def scale(self, scale_factor):
        self.field.scale(scale_factor)
        self.zero_sprite.scale(scale_factor)
        self.one_sprite.scale(scale_factor)

    def move_to(self, x, y):
        delta_x = x + 10 - self.zero_sprite.x
        delta_y = y + 10 - self.zero_sprite.y
        self.zero_sprite.x = x + 10
        self.zero_sprite.y = y + 10
        self.one_sprite.x = x + 10
        self.one_sprite.y = y + 10
        self.field.sprite.x = x
        self.field.sprite.y = y
        self.field.left_bottom = (x, y)
        self.field.right_up = (self.field.right_up[0] + delta_x, self.field.right_up[1] + delta_y)

    def __del__(self):
        del self.field
        del self.zero_sprite
        del self.one_sprite
        gc.collect()
