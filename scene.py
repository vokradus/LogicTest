import gc
import button
import table


class Scene:
    sprites = []
    buttons = []
    tables = []
    bg_color = [0, 0, 0]

    slots = ()

    def __init__(self, sprites, buttons, tables, bg_color):
        self.buttons = buttons
        self.sprites = sprites
        self.tables = tables
        self.bg_color = bg_color

    def draw(self, display):
        display.fill(self.bg_color)
        for sprite in self.sprites:
            sprite.draw(display)
        for table in self.tables:
            table.draw(display)
        for button in self.buttons:
            button.draw(display)
            button.check_unpressed()
            button.check()

    def __del__(self):
        self.sprites.clear()
        self.tables.clear()
        self.buttons.clear()
        del self.sprites
        del self.tables
        del self.buttons
        del self.bg_color
        gc.collect()