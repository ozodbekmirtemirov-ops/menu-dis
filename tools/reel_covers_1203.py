"""Обложки 03.12 (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1203.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, big, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_top3_calls import missed
from reel_toy_capital import jar
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160); MAG = (220, 60, 140, 255)

def calls():
    c = bg((150, 30, 40))
    paste_c(c, pill(["Клиент звонил 3 раза —", "и ушёл к соседу?!"], F("Black", 80), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 450)
    paste_c(c, missed(3), W / 2, 700, 0.9)
    paste_c(c, character("shock", "phone"), W / 2, 1140, 0.62)
    paste_c(c, pill(["Топ-3 бизнеса · Ташкент"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1530)
    return c

def toy():
    c = bg((150, 40, 90))
    paste_c(c, pill(["Мне 13 —", "а мама уже копит", "на мой той?!"], F("Black", 90), (255, 255, 255), MAG, colors=[YEL, (255, 255, 255), (255, 255, 255)]), W / 2, 500)
    paste_c(c, jar(.7), 760, 1080, 0.75)
    paste_c(c, character("shock", "up"), 330, 1110, 0.6)
    paste_c(c, pill(["My Capital · семье"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1530)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("calls", calls), ("toy", toy)]:
        fn().convert("RGB").save(f"{OUT}/2026-12-03_{name}_cover.jpg", quality=92)
    print("ok")
