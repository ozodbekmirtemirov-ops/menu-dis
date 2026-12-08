"""Обложки 08.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Бабушка: кем ты работаешь?!», r2 «Повторение перед четвертной». Usage: reel_covers_1208.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_babushka import msg
from school_game_ui import class_row
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def babushka():
    c = bg((170, 50, 100))
    paste_c(c, pill(["Бабушка: «А ты кем", "работаешь?!»"], F("Black", 76), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, msg("Это как Телеграм?"), W / 2, 740, 0.9)
    paste_c(c, character("shock", "up"), W / 2, 1180, 0.5)
    paste_c(c, pill(["Объясни IT бабушке"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

def quarter():
    c = bg((30, 110, 70))
    paste_c(c, pill(["Повторение", "перед четвертной —", "а класс НЕ спит?!"], F("Black", 74), (255, 255, 255), RED, colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 500)
    paste_c(c, character("shock", "up"), W / 2, 1060, 0.44)
    paste_c(c, class_row(1.0), W / 2, 1330, 0.8)
    paste_c(c, pill(["My School · игра по QR"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    babushka().convert("RGB").save(f"{OUT}/2026-12-08_babushka_cover.jpg", quality=92)
    quarter().convert("RGB").save(f"{OUT}/2026-12-08_school_quarter_cover.jpg", quality=92)
    print("ok")
