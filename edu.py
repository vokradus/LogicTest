import tip_scene

class Edu:
    tips = []
    tip_now_scene = None
    tip_now = 0
    end_func = None
    scale_factor = 1
    display = None

    def __init__(self, tips, end_func, scale_factor, display):
        self.tips = tips
        self.end_func = end_func
        self.tip_now = 0
        self.scale_factor = scale_factor
        self.tip_now_scene = tip_scene.TipScene(tips[self.tip_now], self.prev_tip, self.next_tip, scale_factor, display)
        self.display = display

    def prev_tip(self):
        if self.tip_now == 0:
            self.end_func()
        else:
            self.tip_now -= 1
            self.tip_now_scene = tip_scene.TipScene(self.tips[self.tip_now], self.prev_tip, self.next_tip, self.scale_factor, self.display)

    def next_tip(self):
        if self.tip_now == len(self.tips) - 1:
            self.end_func()
        else:
            self.tip_now += 1
            self.tip_now_scene = tip_scene.TipScene(self.tips[self.tip_now], self.prev_tip, self.next_tip, self.scale_factor, self.display)

    def draw(self, screen):
        self.tip_now_scene.draw(screen)
