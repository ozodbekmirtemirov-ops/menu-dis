"""Обложки 04.12 (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1204.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_site_or_app import dm
from school_game_ui import class_row
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160); GRN = (52, 199, 89, 255)

def site():
    c = bg((140, 30, 90))
    paste_c(c, pill(["Сайт или", "приложение?!"], F("Black", 110), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, dm(1), W / 2, 790, 0.95)
    paste_c(c, character("shock", "up"), W / 2, 1230, 0.55)
    paste_c(c, pill(["Отвечаем за 20 секунд"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

def friday():
    c = bg((30, 110, 70))
    paste_c(c, pill(["Пятница, 6-й урок —", "а класс просит ЕЩЁ?!"], F("Black", 80), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, character("shock", "up"), W / 2, 960, 0.55)
    paste_c(c, class_row(1), W / 2, 1320, 0.85)
    paste_c(c, pill(["My School · урок-игра"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("site", site), ("friday", friday)]:
        fn().convert("RGB").save(f"{OUT}/2026-12-04_{name}_cover.jpg", quality=92)
    print("ok")
