import os
import json
import random
import test
import answers_create
import pyzipper
import sys
import pathlib
import screeninfo

def open_level(level_path, func, font):
    old_dir = os.getcwd()
    if getattr(sys, 'frozen', False):
        old_dir = pathlib.Path(__file__).parent
    path = f"{old_dir}/level"
    if not os.path.exists(path):
        os.mkdir(path)
    os.chdir(old_dir)
    with pyzipper.AESZipFile(f'{level_path}') as zip:
        zip.setpassword("Gfhjkm2".encode())
        zip.extractall(f'{old_dir}/level')
    level_data = json.load(open(f'{old_dir}/level/level.json'))
    level = [f'{old_dir}/level/{level_data["image"]}', level_data["table_top"], 2 ** level_data["num_inputs"], level_data["num_inputs"] + len(level_data["operations"]), func, answers_create.create_answers(level_data["num_inputs"], level_data["operations"]), level_data["level_time"], font]
    return level

def open_test(test_path, func, go_to_main, font, display):
    old_dir = os.getcwd()
    if getattr(sys, 'frozen', False):
        old_dir = pathlib.Path(__file__).parent
    path = f"{old_dir}/test"
    if not os.path.exists(path):
        os.mkdir(path)
    os.chdir(old_dir)
    with pyzipper.AESZipFile(f'{test_path}') as zip:
        zip.setpassword("Gfhjkm".encode())
        zip.extractall(f'{old_dir}/test')
    test_data = json.load(open(f'{old_dir}/test/test.json'))
    levels = [open_level(f'{old_dir}/test/{level_path}', func, font) for level_path in test_data["levels"]]
    random.shuffle(levels)
    test_rel_path = test_path.split("/")[-1]
    idx = test_rel_path.rfind(".")
    if idx == -1:
        test_name = test_rel_path
    else:
        test_name = test_rel_path[:idx]
    scale_factor = min(screeninfo.get_monitors()[0].width / 1920, screeninfo.get_monitors()[0].height / 1200)
    test1 = test.Test(levels, go_to_main, test_data["test_time"], test_name, scale_factor, display)
    return test1