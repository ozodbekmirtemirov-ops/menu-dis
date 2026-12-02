"""Обложки 02.12 (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1202.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, big, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_deadlines import fri_card, NOTES
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def day13():
    c = bg((150, 80, 40))
    paste_c(c, pill(["Мне 13."], F("Black", 120), (255, 255, 255), RED), W / 2, 400)
    paste_c(c, pill(["Утром — школа,", "вечером — клиенты"], F("Black", 76), (20, 20, 24), (255, 255, 255, 255), colors=[(20, 20, 24), PUR]), W / 2, 640)
    paste_c(c, character("happy", "up"), W / 2, 1180, 0.8)
    paste_c(c, pill(["День из жизни IT-компании"], F("Black", 50), (255, 236, 160), (0, 0, 0, 0)), W / 2, 1600)
    return c

def deadlines():
    c = bg((150, 30, 40))
    paste_c(c, pill(["4 дедлайна", "в одну пятницу?!"], F("Black", 96), (255, 255, 255), RED, colors=[YEL, (255, 255, 255)]), W / 2, 480)
    paste_c(c, fri_card(), 700, 950, 0.75)
    paste_c(c, NOTES[0], 880, 1150, 0.7); paste_c(c, NOTES[2], 560, 1180, 0.7)
    paste_c(c, character("shock", "up"), 300, 1150, 0.6)
    paste_c(c, pill(["My Week · студентам"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("day13", day13), ("deadlines", deadlines)]:
        fn().convert("RGB").save(f"{OUT}/2026-12-02_{name}_cover.jpg", quality=92)
    print("ok")
