"""Обложки 21.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Зал: 12 из 100», r2 «В офисе 6 из 20». Usage: reel_covers_1221.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_gym import G_GYM, crowd, dumbbell
from reel_office import G_OFF, desks, clock
sys.argv = _argv
SHK = character("shock", "up")


def gym():
    c = G_GYM.copy()
    paste_c(c, pill(["100 купили абонемент —", "а ходят 12?!"], F("Black", 70), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, crowd(3), W / 2, 980, .7); paste_c(c, dumbbell(.6), 280, 1380); paste_c(c, SHK, 780, 1390, .45)
    return c


def office():
    c = G_OFF.copy()
    paste_c(c, pill(["9:00 — в офисе", "6 из 20?!"], F("Black", 96), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, desks(0), W / 2, 1010, .8); paste_c(c, clock(9, 0, 200), 200, 1420); paste_c(c, SHK, 800, 1420, .45)
    return c


if __name__ == "__main__":
    gym().convert("RGB").save(f"{OUT}/2026-12-21_gym_cover.jpg", quality=92)
    office().convert("RGB").save(f"{OUT}/2026-12-21_office_cover.jpg", quality=92); print("ok")
