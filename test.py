import level_scene
import end_scene
import gc

class Test:
    levels = []
    scene_now = None
    score = 0
    go_to_main = None
    fullscreen = False
    test_time = 0
    current_time = 0
    max_score = 0
    font = None
    test_name = ""
    scale_factor = 1
    display = None

    slots = ()

    def __init__(self, levels, go_to_main, test_time, test_name, scale_factor, display):
        self.levels = levels
        self.font = levels[0][7]
        self.scene_now = level_scene.LevelScene(levels[0][0], levels[0][1], levels[0][2], levels[0][3], self.next_level, levels[0][5], levels[0][6], self.font, scale_factor, display)
        self.go_to_main = go_to_main
        self.test_time = test_time
        self.max_score = len(levels)
        self.test_name = test_name
        self.scale_factor = scale_factor
        self.display = display


    def draw(self, screen):
        if type(self.scene_now) == level_scene.LevelScene:
            self.scene_now.draw(screen, self.test_time * 30 - self.current_time, self.test_time)
            self.current_time += 1
        else:
            self.scene_now.draw(screen)
        if self.current_time >= self.test_time * 30 and self.test_time > 0 and type(self.scene_now) == level_scene.LevelScene:
            self.score += self.scene_now.scene.tables[0].check()
            self.scene_now = end_scene.EndScene(self.score, self.max_score, self.go_to_main, self.scale_factor, self.display)

    def next_level(self):
        print()
        self.score += self.scene_now.scene.tables[0].check()
        self.scene_now.current_time = 0
        del self.levels[0]
        gc.collect()
        if 0 >= len(self.levels):
            self.scene_now = end_scene.EndScene(self.score, self.max_score, self.go_to_main, self.scale_factor, self.display)
            return
        print(self.levels[0][3])
        self.scene_now = level_scene.LevelScene(self.levels[0][0], self.levels[0][1], self.levels[0][2], self.levels[0][3], self.next_level, self.levels[0][5], self.levels[0][6], self.font, self.scale_factor, self.display)

    def reset_level(self):
        self.scene_now = self.levels[0]
        self.score = 0
        self.current_time = 0

    def resize_screen(self):
        if not self.fullscreen:
            self.scene_now.scene.buttons[0].sprite.y += 100
            self.scene_now.scene.buttons[0].left_bottom = (self.scene_now.scene.buttons[0].left_bottom[0], self.scene_now.scene.buttons[0].left_bottom[1] + 100)
            self.scene_now.scene.buttons[0].right_up = (self.scene_now.scene.buttons[0].right_up[0], self.scene_now.scene.buttons[0].right_up[1] + 100)
            #level.scene.sprites[1].y += 100
        else:
            self.scene_now.scene.buttons[0].sprite.y -= 100
            self.scene_now.scene.buttons[0].left_bottom = (self.scene_now.scene.buttons[0].left_bottom[0], self.scene_now.scene.buttons[0].left_bottom[1] - 100)
            self.scene_now.scene.buttons[0].right_up = (self.scene_now.scene.buttons[0].right_up[0], self.scene_now.scene.buttons[0].right_up[1] - 100)
            #level.scene.sprites[1].y -= 100
        if not self.fullscreen:
            self.fullscreen = True
        else:
            self.fullscreen = False

    def scale(self, scale_factor):
        self.scene_now.scale(scale_factor)
        self.scale_factor = scale_factor

    def __del__(self):
        self.levels.clear()
        del self.levels
        del self.font
        del self.scene_now
        del self.go_to_main
        del self.test_time
        del self.max_score
        gc.collect()