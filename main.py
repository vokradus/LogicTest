import gc
import pygame
import sys
import button
import scene
import sprite
import test
from sprite import Sprite
import file_opener
import os
import screeninfo
import name_enter_scene
import json
from datetime import datetime
import edu
import pathlib
import net_client

cwd = os.getcwd()
cur_test = 0
start = True
name_enter = False
name = ""
edu_flag = False
edu1 = None
net_client1 = None
scale_factor = min(screeninfo.get_monitors()[0].width / 1920, screeninfo.get_monitors()[0].height / 1200)
display = None

def create_net_client():
    global net_client1
    global cwd
    if not os.path.exists(f'{cwd}/net_settings.json'):
        json.dump({"server_ip" : "192.168.1.50", "port" : 8000}, open(f'{cwd}/net_settings.json', 'w', encoding="utf-8"), indent=4, ensure_ascii=False)
    net_settings = json.load(open(f'{cwd}/net_settings.json', 'r', encoding="utf-8"))
    net_client1 = net_client.NetClient(net_settings["server_ip"], net_settings["port"])

if getattr(sys, 'frozen', False):
    os.chdir(pathlib.Path(__file__).parent)

def end_edu():
    global edu_flag
    global edu1
    edu_flag = False
    edu1 = edu.Edu(["tip1.png", "tip2.png", "tip3.png"], end_edu, scale_factor, display)

edu1 = None

def start_edu():
    global edu_flag
    edu_flag = True

def save_result():
    global start
    global net_client1
    if not start:
        global name
        global test1
        result = test1.score / test1.max_score * 100
        if result < 50:
            grade = 2
        elif result < 60:
            grade = 3
        elif result < 80:
            grade = 4
        else:
            grade = 5
        folder_path = f"{cwd}/results/{name}"
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        json.dump({"test_name" : test1.test_name, "finish_time" : datetime.now().strftime("%Y.%m.%d_%H:%M:%S"),"name": name, "score": test1.score, "test_time" : test1.current_time / 30, "max_score": test1.max_score, "grade": grade}, open(f'{cwd}/results/{name}/{name}_result_{datetime.now().strftime("Y.%m.%d_%H.%M.%S")}.json', 'w', encoding="utf-8"), indent=4, ensure_ascii=False)
        net_client1.upload_all(cwd)


def save_to(text):
    global name
    global name_enter
    name = text
    name_enter = False
    print(text)

def game_over():
    global start
    global test1
    save_result()
    start = True
    del test1
    gc.collect()

def func():
    return

def game_start3():
    global start
    global cur_test
    global test1
    global font
    global name_enter
    global name_enter_scene1
    test1 = file_opener.open_test("test1.tst", func, game_over, font, display)
    cur_test = 0
    if not name_enter:
        name_enter = True
        start = False
        name_enter_scene1 = name_enter_scene.NameEnterScene(save_to, font, scale_factor, display)
    else:
        name_enter = False

def game_start4():
    global start
    global cur_test
    global test1
    global name_enter
    global name_enter_scene1
    test1 = file_opener.open_test("test2.tst", func, game_over, font, display)
    cur_test = 1
    if not name_enter:
        name_enter = True
        start = False
        name_enter_scene1 = name_enter_scene.NameEnterScene(save_to, font, scale_factor, display)
    else:
        name_enter = False

def game_start5():
    global start
    global cur_test
    global test1
    global name_enter
    global name_enter_scene1
    test1 = file_opener.open_test("test3.tst", func, game_over, font, display)
    cur_test = 2
    if not name_enter:
        name_enter = True
        start = False
        name_enter_scene1 = name_enter_scene.NameEnterScene(save_to, font, scale_factor, display)
    else:
        name_enter = False
        cur_test = 2

pygame.init()

font = pygame.font.Font(None, 45)

display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

edu1 = edu.Edu(["tip1.png", "tip2.png", "tip3.png"], end_edu, scale_factor, display)

test1 = file_opener.open_test("test1.tst", func, game_over, font, display)

start_scene = scene.Scene([Sprite(0, 200, "главный экран.png", display)], [button.Button(sprite.Sprite(screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50 - 150, "тесты 3.png", display), (screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50 - 150), (screeninfo.get_monitors()[0].width / 2 + 100, screeninfo.get_monitors()[0].height / 2 + 50 - 150), game_start3, True), button.Button(sprite.Sprite(screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50, "тесты 4.png", display), (screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50), (screeninfo.get_monitors()[0].width / 2 + 100, screeninfo.get_monitors()[0].height / 2 + 50), game_start4, True), button.Button(sprite.Sprite(screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50 + 150, "тесты 5.png", display), (screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50 + 150), (screeninfo.get_monitors()[0].width / 2 + 100, screeninfo.get_monitors()[0].height / 2 + 50 + 150), game_start5, True), button.Button(sprite.Sprite(screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50 + 300, "обучение.png", display), (screeninfo.get_monitors()[0].width / 2 - 100, screeninfo.get_monitors()[0].height / 2 - 50 + 300), (screeninfo.get_monitors()[0].width / 2 + 100, screeninfo.get_monitors()[0].height / 2 + 50 + 300), start_edu, True)], [], (34, 177, 76), scale_factor)

pygame.display.set_caption("Logic Test")
pygame.display.set_icon(pygame.image.load('icon.png'))

name_enter_scene1 = name_enter_scene.NameEnterScene(save_to, font, scale_factor, display)

start_scene.sprites[0].link_to("center_x")
for button in start_scene.buttons:
    button.link_to("center_x")

fullscreen = False

clock = pygame.time.Clock()

reset_time = 5 * 30
upload_time = 180 * 30
if not os.path.exists(f'{cwd}/results'):
    os.makedirs(f'{cwd}/results')

create_net_client()
net_client1.upload_all(cwd)

while True:
    clock.tick(30)
    if not name_enter_scene1.text_enter_field.active or not name_enter:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                save_result()
                pygame.quit()
                for file in os.listdir(f'{os.getcwd()}/level'):
                    os.remove(f'{os.getcwd()}/level/{file}')
                for file in os.listdir(f'{os.getcwd()}/test'):
                    os.remove(f'{os.getcwd()}/test/{file}')
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                if not fullscreen:
                    display = pygame.display.set_mode((screeninfo.get_monitors()[0].width, screeninfo.get_monitors()[0].height), pygame.NOFRAME, pygame.RESIZABLE)
                    pygame.display.toggle_fullscreen()
                    fullscreen = True
                    test1.resize_screen()
                else:
                    display = pygame.display.set_mode((screeninfo.get_monitors()[0].width, screeninfo.get_monitors()[0].height - 75))
                    fullscreen = False
                    test1.resize_screen()
    if not start and not name_enter and not edu_flag:
        test1.draw(display)
    elif not start and not edu_flag:
        name_enter_scene1.draw(display)
    elif edu_flag:
        edu1.draw(display)
    else:
        start_scene.draw(display)
    pygame.display.update()
    reset_time -= 1
    upload_time -= 1
    if reset_time <= 0:
        gc.collect()
        reset_time = 5 * 30
    if upload_time <= 0:
        net_client1.upload_all(cwd)
        upload_time = 180 * 30