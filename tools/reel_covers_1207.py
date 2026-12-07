"""Обложки 07.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Мифы — только для больших компаний?!», r2 «Купи лепёшку!». Usage: reel_covers_1207.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_myths2 import stamp
from reel_lepeshka import lepeshka, msg
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def myths():
    c = bg((160, 30, 40))
    paste_c(c, pill(["Приложение —", "только для больших?!"], F("Black", 80), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, stamp("МИФ"), 760, 850, 0.8)
    paste_c(c, character("shock", "up"), 330, 1150, 0.55)
    paste_c(c, pill(["2 мифа о приложениях"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

def lep():
    c = bg((170, 90, 20))
    paste_c(c, pill(["Мама: «Купи лепёшку!»", "а я опять забыл?!"], F("Black", 72), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, lepeshka(320), 780, 920, 0.95)
    paste_c(c, character("shock", "up"), 320, 1150, 0.55)
    paste_c(c, pill(["Напоминание в My Week"], F("Black", 52), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    myths().convert("RGB").save(f"{OUT}/2026-12-07_myths_cover.jpg", quality=92)
    lep().convert("RGB").save(f"{OUT}/2026-12-07_lepeshka_cover.jpg", quality=92)
    print("ok")
