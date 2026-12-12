import gc
import button
import sprite


class TextField:
    field = None
    current_value = False
    zero_sprite = None
    one_sprite = None

    slots = ()

    def __init__(self, x, y):
        self.field = button.Button(sprite.Sprite(x, y, "ячейка.png"), (x, y), (x + 50, y + 50), self.swap_value, True)
        self.zero_sprite = sprite.Sprite(x + 10, y + 10, "0.png")
        self.one_sprite = sprite.Sprite(x + 10, y + 10, "1.png")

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

    def __del__(self):
        del self.field
        del self.zero_sprite
        del self.one_sprite
        gc.collect()
