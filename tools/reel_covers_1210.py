"""Обложки 10.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Два тоя в одну субботу?!», r2 «У друга ДР — а я забыл?!». Usage: reel_covers_1210.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_toyxona import notebook
from reel_birthday import clock
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def toy():
    c = bg((170, 40, 50))
    paste_c(c, pill(["Два тоя", "в одну субботу?!"], F("Black", 92), (255, 255, 255), RED, colors=[YEL, (255, 255, 255)]), W / 2, 480)
    paste_c(c, notebook(1, circle=1), W / 2, 860, 0.8)
    paste_c(c, character("shock", "up"), W / 2, 1290, 0.4)
    paste_c(c, pill(["Тойхона · брони без тетрадки"], F("Black", 48), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

def bday():
    c = bg((40, 40, 140))
    paste_c(c, pill(["У друга ДР —", "а я забыл?!"], F("Black", 96), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 480)
    paste_c(c, clock("23:58"), W / 2, 820, 0.85)
    paste_c(c, character("shock", "up"), W / 2, 1250, 0.44)
    paste_c(c, pill(["My Week · все ДР с напоминанием"], F("Black", 46), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    toy().convert("RGB").save(f"{OUT}/2026-12-10_toyxona_cover.jpg", quality=92)
    bday().convert("RGB").save(f"{OUT}/2026-12-10_birthday_cover.jpg", quality=92)
    print("ok")
