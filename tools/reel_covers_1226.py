"""Обложка 26.12 r1 «Кто съел все мандарины?» (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1226.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_mandarin as rm
OUT = sys.argv[1]


def mc():
    c = rm.G_ORG.copy()
    paste_c(c, pill(["Кто съел все", "мандарины?"], F("Black", 92), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, rm.bowl(0), 330, 1200, 1)
    for x, y, r in [(170, 1010, 20), (520, 980, -50), (320, 950, 80)]: paste_c(c, rm.peel(110, r), x, y, 1)
    paste_c(c, rm.SHK, 800, 1170, .55)
    paste_c(c, pill(["Расследование"], F("Bold", 50), WHITE, (90, 70, 55, 255)), W / 2, 680)
    return c


if __name__ == "__main__":
    mc().convert("RGB").save(f"{OUT}/2026-12-26_mandarin_cover.jpg", quality=92); print("ok")
