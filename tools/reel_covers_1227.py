"""Обложки 27.12: r1 «Ёлка заговорила», r2 «Весь чат молчит» (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1227.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_yolka_talks as ry
import reel_granny_door as rg
OUT = sys.argv[1]


def c1():
    c = ry.G_NIGHT.copy(); ry.clock(c)
    paste_c(c, pill(["Три часа ночи…", "ЁЛКА ЗАГОВОРИЛА"], F("Black", 88), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 500)
    paste_c(c, ry.ytree(0, "angry", talk=True), 360, 1180, .8); paste_c(c, ry.SHK, 830, 1200, .5)
    return c


def c2():
    c = rg.G_BLU.copy()
    paste_c(c, pill(["Кто встретит бабушку?", "ВЕСЬ ЧАТ МОЛЧИТ"], F("Black", 80), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 500)
    paste_c(c, rg.chat_phone(0, 0), 420, 1150, .62); paste_c(c, rg.granny("wait", .55), 860, 1180, 1)
    return c


if __name__ == "__main__":
    c1().convert("RGB").save(f"{OUT}/2026-12-27_yolka_cover.jpg", quality=92)
    c2().convert("RGB").save(f"{OUT}/2026-12-27_granny_door_cover.jpg", quality=92); print("ok")
