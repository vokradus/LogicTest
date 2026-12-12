import scene
import sprite
import button
import screeninfo

class TipScene:
    scene = None

    def __init__(self, scene_picture, prev_func, next_func):
        self.scene = scene.Scene([sprite.Sprite(0, 0, scene_picture)], [button.Button(sprite.Sprite(0, screeninfo.get_monitors()[0].height - 200, "Назад.png"), (0, screeninfo.get_monitors()[0].height - 200), (200, screeninfo.get_monitors()[0].height - 100), prev_func, True), button.Button(sprite.Sprite(screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 200, "Далее.png"), (screeninfo.get_monitors()[0].width - 200, screeninfo.get_monitors()[0].height - 200), (screeninfo.get_monitors()[0].width, screeninfo.get_monitors()[0].height - 100), next_func, True)], [], (255, 255, 255))

    def draw(self, screen):
        self.scene.draw(screen)
