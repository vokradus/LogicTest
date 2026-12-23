import scene
import sprite
import button
import screeninfo

class TipScene:
    scene = None
    scale_factor = 1

    def __init__(self, scene_picture, prev_func, next_func, scale_factor, display):
        self.scene = scene.Scene([sprite.Sprite(0, 0, scene_picture, display)], [button.Button(sprite.Sprite(0, screeninfo.get_monitors()[0].height - 200, "Назад.png", display), (0, screeninfo.get_monitors()[0].height - 200), (200, screeninfo.get_monitors()[0].height - 100), prev_func, True), button.Button(sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 200, "Далее.png", display), (screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 200), (screeninfo.get_monitors()[0].width, screeninfo.get_monitors()[0].height - 100), next_func, True)], [], (255, 255, 255), scale_factor)
        self.scale_factor = scale_factor
        self.scene.buttons[0].link_to("left_bottom")
        self.scene.buttons[1].link_to("right_bottom")

    def draw(self, screen):
        self.scene.draw(screen)

    def scale(self, scale_factor):
        self.scene.scale(scale_factor)
