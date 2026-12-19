"""Обложки 19.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Салон 31 декабря», r2 «4 оливье». Usage: reel_covers_1219.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_salon import G_PNK, mirror, counter, LADY, SHK
from reel_olivie import G_NGT, table, KIDS
from reel_santa import snow
sys.argv = _argv

def salon():
    c = snow(G_PNK.copy(), 1.3)
    paste_c(c, pill(["31 декабря:", "40 записей —", "а мастеров 4?!"], F("Black", 84), WHITE, RED + (255,), colors=[WHITE, WHITE, YEL]), W / 2, 470)
    for i in range(4): paste_c(c, mirror(0.8, True, i), 190 + i * 233, 820)
    paste_c(c, SHK, 420, 1250, 0.45); paste_c(c, counter(40), 790, 1200)
    for i in range(4): paste_c(c, LADY["wow"][i], 170 + i * 247, 1540, 0.8)
    return c

def oliv():
    c = snow(G_NGT.copy(), 2.1)
    paste_c(c, pill(["4 оливье —", "а хлеба нет?!"], F("Black", 100), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, SHK, W / 2, 940, 0.5)
    paste_c(c, table(1), W / 2, 1360)
    return c

if __name__ == "__main__":
    salon().convert("RGB").save(f"{OUT}/2026-12-19_salon_cover.jpg", quality=92)
    oliv().convert("RGB").save(f"{OUT}/2026-12-19_olivie_cover.jpg", quality=92); print("ok")
