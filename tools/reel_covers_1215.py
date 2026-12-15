"""Обложки 15.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Садик: 5-й звонок», r2 «Пришли 7 из 10». Usage: reel_covers_1215.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_covers import bg
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_kindergarten import call, KIDS
from reel_football7 import PITCH, squad
sys.argv = _argv

def kg():
    c = bg((170, 40, 50))
    paste_c(c, pill(["Мама звонит в садик —", "5-й раз за утро?!"], F("Black", 72), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 440)
    for i, (n, tm) in enumerate([(3, "09:10"), (4, "09:40"), (5, "10:05")]): paste_c(c, call(n, tm), W / 2, 650 + i * 130)
    paste_c(c, character("shock", "up"), W / 2, 1260, 0.5)
    paste_c(c, KIDS[1], 170, 1380, 1.1); paste_c(c, KIDS[3], 910, 1380, 1.1)
    paste_c(c, pill(["Приложение для садика"], F("Black", 46), INK, WHITE + (255,)), W / 2, 1600)
    return c

def fb():
    c = PITCH.copy()
    paste_c(c, pill(["«Буду» написали 10 —", "а пришли 7?!"], F("Black", 76), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 440)
    squad(c, 7, 680)
    paste_c(c, character("shock", "up"), W / 2, 1260, 0.5); paste_c(c, ball(85, .4), 880, 1440)
    paste_c(c, pill(["Узнал своего друга?"], F("Black", 46), INK, WHITE + (255,)), W / 2, 1600)
    return c

if __name__ == "__main__":
    kg().convert("RGB").save(f"{OUT}/2026-12-15_kindergarten_cover.jpg", quality=92)
    fb().convert("RGB").save(f"{OUT}/2026-12-15_football7_cover.jpg", quality=92); print("ok")
