"""Обложки 25.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Каждый вечер бабушка ждала у окна…», r2 «Я ВНУТРИ своего телефона». Usage: reel_covers_1225.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_granny_call import G_NIGHT, stars, window
from reel_in_phone import G_IN, room, app_char, mw, phone_rim, OZ_SHK
OUT = sys.argv[1]


def gc():
    c = G_NIGHT.copy(); c.alpha_composite(stars(0))
    paste_c(c, pill(["Каждый вечер бабушка", "ждала у окна…"], F("Black", 76), WHITE, (0, 0, 0, 210), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, window(), W / 2, 1180, 1.05)
    return c


def ip():
    c = G_IN.copy(); c.alpha_composite(room(0))
    paste_c(c, pill(["Я ВНУТРИ своего", "телефона"], F("Black", 92), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, mw(s=240), 270, 1180, 1); paste_c(c, OZ_SHK, 700, 1200, .6)
    phone_rim(c)
    return c


if __name__ == "__main__":
    gc().convert("RGB").save(f"{OUT}/2026-12-25_granny_call_cover.jpg", quality=92)
    ip().convert("RGB").save(f"{OUT}/2026-12-25_in_phone_cover.jpg", quality=92); print("ok")
