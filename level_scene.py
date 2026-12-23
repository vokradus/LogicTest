import gc
import button
import scene
import sprite
import table
import screeninfo
import math

def func_null():
    return 0


class LevelScene:
    scene = None
    level_time = 0
    current_time = 0
    font = None
    slots = ()
    timers_level = []
    timers_test = []
    cur_timer_level = 0
    cur_timer_test = 0
    scale_factor = 1

    def __init__(self, picture, table_top, rows, cols, func, answers, level_time, font, scale_factor, display):
        print(screeninfo.get_monitors()[0].height - math.floor(200 * scale_factor))
        self.scene = scene.Scene([sprite.Sprite(0, 0, picture, display)], [button.Button(sprite.Sprite(0, screeninfo.get_monitors()[0].height - 103 - math.floor(103 * scale_factor), "Проверить.png", display), (0, screeninfo.get_monitors()[0].height - 200), (0 + 200, screeninfo.get_monitors()[0].height - 100), func, True, link_type="left_bottom")], [table.Table(screeninfo.get_monitors()[0].width - cols * 50 - 200, 200, table_top, rows, cols, answers, font, display)], (255, 255, 255), scale_factor)
        self.level_time = level_time
        self.font = font
        self.timers_level = [sprite.Sprite(screeninfo.get_monitors()[0].width - 400, screeninfo.get_monitors()[0].height - 400, "time80.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 400, screeninfo.get_monitors()[0].height - 400, "time60.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 400, screeninfo.get_monitors()[0].height - 400, "time40.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 400, screeninfo.get_monitors()[0].height - 400, "time20.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 400, screeninfo.get_monitors()[0].height - 400, "time0.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 400, screeninfo.get_monitors()[0].height - 400, "time_end.png", display)]
        self.timers_test = [sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 400, "time80.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 400, "time60.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 400, "time40.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 400, "time20.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 400, "time0.png", display), sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 400, "time_end.png", display)]
        self.scale(scale_factor)
        self.scene.buttons[0].link_to("left_bottom")
        for i in range(len(self.timers_test)):
            self.timers_test[i].link_to("right_bottom")
            self.timers_level[i].x = self.timers_test[i].x - 200
            self.timers_level[i].y = self.timers_test[i].y

    def draw(self, display, test_time, max_test_time):
        self.scene.draw(display)
        if self.level_time > 0:
            self.current_time += 1
            if self.current_time > self.level_time * 30:
                self.current_time = 0
                self.scene.buttons[0].func()
            if (self.level_time * 30 - self.current_time) / self.level_time / 30 > 0.8:
                self.cur_timer_level = 0
            elif (self.level_time * 30 - self.current_time) / self.level_time / 30 > 0.6:
                self.cur_timer_level = 1
            elif (self.level_time * 30 - self.current_time) / self.level_time / 30 > 0.4:
                self.cur_timer_level = 2
            elif (self.level_time * 30 - self.current_time) / self.level_time / 30 > 0.2:
                self.cur_timer_level = 3
            elif (self.level_time * 30 - self.current_time) / self.level_time / 30 > 0:
                self.cur_timer_level = 4
            else:
                self.cur_timer_level = 5
            self.timers_level[self.cur_timer_level].draw(display)
        if max_test_time > 0:
            if test_time / max_test_time / 30 > 0.8:
                self.cur_timer_test = 0
            elif test_time / max_test_time / 30 > 0.6:
                self.cur_timer_test = 1
            elif test_time / max_test_time / 30 > 0.4:
                self.cur_timer_test = 2
            elif test_time / max_test_time / 30 > 0.2:
                self.cur_timer_test = 3
            elif test_time / max_test_time / 30 > 0:
                self.cur_timer_test = 4
            else:
                self.cur_timer_test = 5
            self.timers_test[self.cur_timer_test].draw(display)

    def scale(self, scale_factor):
        if self.scene.scale_factor != scale_factor:
            self.scene.scale(scale_factor)
        for level_timer in self.timers_level:
            level_timer.scale(scale_factor)
        for test_timer in self.timers_test:
            test_timer.scale(scale_factor)
        self.scale_factor = scale_factor

    def __del__(self):
        del self.scene
        del self.cur_timer_level
        del self.cur_timer_test
        self.timers_level.clear()
        del self.timers_level
        self.timers_test.clear()
        del self.timers_test
        del self.font
        gc.collect()
