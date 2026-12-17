"""Обложки 17.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Шкаф», r2 «Тайный Санта». Usage: reel_covers_1217.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_wardrobe import ROOM, wardrobe, SH
from reel_santa import G_RED, snow, grid, person, SAD
sys.argv = _argv

def wd():
    c = ROOM.copy(); paste_c(c, wardrobe(760, 620), W / 2 + 60, 1020)
    paste_c(c, pill(["Шкаф на 10 см", "БОЛЬШЕ ниши?!"], F("Black", 92), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 440)
    paste_c(c, SH, 260, 1260, 0.56); paste_c(c, pill(["Кто виноват?"], F("Black", 60), INK, WHITE + (255,)), 730, 1500)
    return c

def sn():
    c = snow(G_RED.copy(), 1)
    paste_c(c, pill(["30 учеников —", "а подарков 29?!"], F("Black", 92), WHITE, (24, 24, 32, 255), colors=[WHITE, YEL]), W / 2, 440)
    grid(c, 29, 650); person(c, SAD, W / 2, 1440, 0.38); paste_c(c, pill(["А я?!"], F("Black", 64), INK, WHITE + (255,)), 830, 1400)
    return c

if __name__ == "__main__":
    wd().convert("RGB").save(f"{OUT}/2026-12-17_wardrobe_cover.jpg", quality=92)
    sn().convert("RGB").save(f"{OUT}/2026-12-17_santa_cover.jpg", quality=92); print("ok")
