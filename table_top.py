import sprite

class TableTop:
    cols = []
    func_sprite = None
    x, y = 0, 0
    def __init__(self, x, y, inp_cnt, cols_cnt, func, font):
        self.x = x
        self.y = y
        if inp_cnt == 2:
            self.cols.append(sprite.Sprite(x, y, "col_A.png"))
            self.cols.append(sprite.Sprite(x + 52, y, "col_B.png"))
            for i in range(cols_cnt - inp_cnt - 1):
                self.cols.append(sprite.Sprite(x + 52 * 2 + i * 52, y, "unnamed_col.png"))
            self.cols.append(sprite.Sprite(x + (cols_cnt - 1) * 52, y, "f_col.png"))
        if inp_cnt == 3:
            self.cols = []
            self.cols.append(sprite.Sprite(x, y, "col_A.png"))
            self.cols.append(sprite.Sprite(x + 52, y, "col_B.png"))
            self.cols.append(sprite.Sprite(x + 52 * 2, y, "col_C.png"))
            for i in range(cols_cnt - inp_cnt - 1):
                self.cols.append(sprite.Sprite(x + 52 * 3 + i * 52, y, "unnamed_col.png"))
            self.cols.append(sprite.Sprite(x + (cols_cnt - 1) * 52, y, "f_col.png"))
        self.func_sprite = font.render("f=" + func, True, (0, 0, 0))

    def draw(self, screen):
        for col in self.cols:
            col.draw(screen)
        screen.blit(self.func_sprite, (self.x, self.y - 52))
