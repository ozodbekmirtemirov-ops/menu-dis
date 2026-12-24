"""Обложки 24.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Химчистка: 10 рубашек — вернули 9?!», r2 «Ёлка в садике: детей 25 — подарков 19?!». Usage: reel_covers_1224.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_himchistka import G_BLU, rack
from reel_sadik import G_NY, snow, scene
sys.argv = _argv
SHK = character("shock", "up")


def him():
    c = G_BLU.copy()
    paste_c(c, pill(["Сдал 10 рубашек —", "а вернули 9?!"], F("Black", 80), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, pill(["Химчистка"], F("Black", 56), INK, WHITE + (255,)), W / 2, 680)
    paste_c(c, rack(0, 9), W / 2, 1020, .9); paste_c(c, SHK, W / 2, 1450, .4)
    return c


def sad():
    c = G_NY.copy(); c.alpha_composite(snow(0))
    paste_c(c, pill(["Детей 25 —", "а подарков 19?!"], F("Black", 84), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 450)
    paste_c(c, pill(["Ёлка в садике"], F("Black", 56), INK, WHITE + (255,)), W / 2, 660)
    paste_c(c, scene(0, 19), W / 2, 1180, .8)
    return c


if __name__ == "__main__":
    him().convert("RGB").save(f"{OUT}/2026-12-24_himchistka_cover.jpg", quality=92)
    sad().convert("RGB").save(f"{OUT}/2026-12-24_sadik_cover.jpg", quality=92); print("ok")
