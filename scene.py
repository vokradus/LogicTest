import gc
import button
import table


class Scene:
    sprites = []
    buttons = []
    tables = []
    bg_color = [0, 0, 0]
    scale_factor = 1

    slots = ()

    def __init__(self, sprites, buttons, tables, bg_color, scale_factor):
        self.buttons = buttons
        self.sprites = sprites
        self.tables = tables
        self.bg_color = bg_color
        self.scale(scale_factor)


    def draw(self, display):
        display.fill(self.bg_color)
        for sprite in self.sprites:
            sprite.draw(display)
        for table_i in self.tables:
            table_i.draw(display)
        for button_i in self.buttons:
            button_i.draw(display)
            button_i.check_unpressed()
            button_i.check()

    def scale(self, scale_factor):
        for sprite in self.sprites:
            sprite.scale(scale_factor)
        for button_i in self.buttons:
            button_i.scale(scale_factor)
        for table_i in self.tables:
            table_i.scale(scale_factor)
        self.scale_factor = scale_factor

    def __del__(self):
        self.sprites.clear()
        self.tables.clear()
        self.buttons.clear()
        del self.sprites
        del self.tables
        del self.buttons
        del self.bg_color
        gc.collect()