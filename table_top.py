import sprite
import pygame

class TableTop:
    cols = []
    func_sprite = None
    x, y = 0, 0
    scale_factor = 1
    def __init__(self, x, y, inp_cnt, cols_cnt, func, font, display):
        self.x = x
        self.y = y
        if inp_cnt == 2:
            self.cols = []
            self.cols.append(sprite.Sprite(x, y, "col_A.png", display))
            self.cols.append(sprite.Sprite(x + 52, y, "col_B.png", display))
            for i in range(cols_cnt - inp_cnt - 1):
                self.cols.append(sprite.Sprite(x + 52 * 2 + i * 52, y, "unnamed_col.png", display))
            self.cols.append(sprite.Sprite(x + (cols_cnt - 1) * 52, y, "f_col.png", display))
            print(1)
        if inp_cnt == 3:
            self.cols = []
            self.cols.append(sprite.Sprite(x, y, "col_A.png", display))
            self.cols.append(sprite.Sprite(x + 52, y, "col_B.png", display))
            self.cols.append(sprite.Sprite(x + 52 * 2, y, "col_C.png", display))
            for i in range(cols_cnt - inp_cnt - 1):
                self.cols.append(sprite.Sprite(x + 52 * 3 + i * 52, y, "unnamed_col.png", display))
            self.cols.append(sprite.Sprite(x + (cols_cnt - 1) * 52, y, "f_col.png", display))
            print(2)
        self.func_sprite = font.render("f=" + func, True, (0, 0, 0))
        self.scale_factor = 1
        print(len(self.cols))

    def draw(self, screen):
        for col in self.cols:
            col.draw(screen)
        screen.blit(self.func_sprite, (self.x, self.y - 52))

    def scale(self, scale_factor):
        i = 0
        self.y = self.y + 52 - 52 * scale_factor / self.scale_factor
        for col in self.cols:
            col.scale(scale_factor)
            col.x = self.x + i * 52 * scale_factor
            col.y = self.y
            i += 1
        self.func_sprite = pygame.transform.scale(self.func_sprite, (self.func_sprite.get_width() * scale_factor / self.scale_factor, self.func_sprite.get_height() * scale_factor / self.scale_factor))
        self.scale_factor = scale_factor
