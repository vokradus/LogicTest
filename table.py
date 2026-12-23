import gc
import sprite
import text_field
import math
import table_top

def func_null():
    return

class Table:
    table_top = None
    matrix = None
    x, y = 0, 0
    answers = []
    scale_factor = 1

    slots = ()

    def __init__(self, x, y, table_top1, rows, cols, answers, font, display):
        self.table_top = table_top.TableTop(x, y, math.floor(math.log2(rows)), cols, table_top1, font, display)
        self.x = x
        self.y = y
        self.matrix = [[text_field.TextField(x + i * 52, y + j * 52 + 52, display) for i in range(cols)] for j in range(rows)]
        if math.floor(math.log2(rows)) == 2:
            now = 0
            for i in [False, True]:
                for j in [False, True]:
                    self.matrix[now][0].current_value = i
                    self.matrix[now][0].field.func = func_null
                    self.matrix[now][1].current_value = j
                    self.matrix[now][1].field.func = func_null
                    now += 1
        elif math.floor(math.log2(rows)) == 3:
            now = 0
            for i in [False, True]:
                for j in [False, True]:
                    for k in [False, True]:
                        self.matrix[now][0].current_value = i
                        self.matrix[now][0].field.func = func_null
                        self.matrix[now][1].current_value = j
                        self.matrix[now][1].field.func = func_null
                        self.matrix[now][2].current_value = k
                        self.matrix[now][2].field.func = func_null
                        now += 1
        self.answers = answers
        self.scale_factor = 1

    def draw(self, display):
        self.table_top.draw(display)
        for row in self.matrix:
            for el in row:
                el.draw(display)

    def check(self):
        correct = True
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix[i])):
                if self.matrix[i][j].current_value != self.answers[i][j]:
                    correct = False
                if self.matrix[i][j].field.func != func_null: self.matrix[i][j].current_value = False
        return correct

    def scale(self, scale_factor):
        self.table_top.scale(scale_factor)
        i = 0
        for row in self.matrix:
            j = 0
            for el in row:
                el.scale(scale_factor)
                el.move_to(self.x + j * 52 / self.scale_factor * scale_factor, self.y + 52 + i * 52 / self.scale_factor * scale_factor)
                j += 1
            i += 1
        self.scale_factor = scale_factor


    def __del__(self):
        self.matrix.clear()
        del self.matrix
        del self.table_top
        del self.x
        del self.y
        del self.answers
        gc.collect()
