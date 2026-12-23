"""Обложки 23.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Врач: 15:00 — принял в 16:30?!», r2 «Корпоратив: скинулись 20 — пришли 35?!». Usage: reel_covers_1223.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_doctor import G_HOS, door, bench
from reel_office import clock
from reel_korporativ import G_HALL, garland, hall
sys.argv = _argv
SHK = character("shock", "up")


def doctor():
    c = G_HOS.copy()
    paste_c(c, pill(["Запись на 15:00 —", "а принял в 16:30?!"], F("Black", 76), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, clock(16, 30, 300), 290, 860); paste_c(c, door(), 790, 900, .9)
    paste_c(c, bench(8, 0), W / 2, 1230, .9); paste_c(c, SHK, W / 2, 1480, .4)
    return c


def korp():
    c = G_HALL.copy(); c.alpha_composite(garland(0), (0, 200))
    paste_c(c, pill(["Скинулись 20 —", "а пришли 35?!"], F("Black", 84), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, pill(["Корпоратив"], F("Black", 56), INK, WHITE + (255,)), W / 2, 680)
    paste_c(c, hall(0, 35), W / 2, 1150, .85); paste_c(c, SHK, W / 2, 1480, .4)
    return c


if __name__ == "__main__":
    doctor().convert("RGB").save(f"{OUT}/2026-12-23_doctor_cover.jpg", quality=92)
    korp().convert("RGB").save(f"{OUT}/2026-12-23_korp_cover.jpg", quality=92); print("ok")
