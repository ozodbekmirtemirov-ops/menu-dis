"""Обложки 09.12 (JPEG 1080x1920, главное в центре 3:4): r1 «6 часов в телефоне?!», r2 «Нашёл $100 в старой куртке?!». Usage: reel_covers_1209.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_screen_time import screen_card
from reel_jacket_money import bill, jacket
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def screen():
    c = bg((170, 40, 50))
    paste_c(c, pill(["Мама: «6 часов", "в телефоне?!»"], F("Black", 82), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, screen_card(1, split=1), W / 2, 800, 0.85)
    paste_c(c, character("shock", "up"), W / 2, 1230, 0.42)
    paste_c(c, pill(["4 из 6 часов — работа"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

def jacket_c():
    c = bg((20, 110, 60))
    paste_c(c, pill(["Нашёл $100", "в старой куртке?!"], F("Black", 88), (255, 255, 255), RED, colors=[YEL, (255, 255, 255)]), W / 2, 480)
    paste_c(c, jacket(), 760, 1050, 0.75)
    paste_c(c, bill(), 740, 800, 0.9)
    paste_c(c, character("shock", "up"), 330, 1150, 0.46)
    paste_c(c, pill(["My Capital · всё в сумах"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    screen().convert("RGB").save(f"{OUT}/2026-12-09_screen_time_cover.jpg", quality=92)
    jacket_c().convert("RGB").save(f"{OUT}/2026-12-09_jacket_money_cover.jpg", quality=92)
    print("ok")
