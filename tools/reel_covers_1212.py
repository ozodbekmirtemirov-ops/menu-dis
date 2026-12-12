"""Обложки 12.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Суббота — очередь 2 часа?!», r2 «Доллар вырос — а в сумах?!». Usage: reel_covers_1212.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_carwash import car, sign, CAR_COLS
from reel_dollar_capital import rate_chart
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def wash():
    c = bg((170, 40, 50))
    paste_c(c, pill(["Суббота — а на мойке", "очередь 2 часа?!"], F("Black", 78), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 480)
    paste_c(c, sign(), 330, 720, 0.75)
    for i in range(3): paste_c(c, car(CAR_COLS[i]), 200 + i * 230, 960 + (i % 2) * 40, 0.8)
    paste_c(c, character("shock", "up"), 800, 1230, 0.38)
    paste_c(c, pill(["Онлайн-очередь · ты 3-й, 14:20"], F("Black", 44), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

def dollar():
    c = bg((20, 110, 60))
    paste_c(c, pill(["Доллар вырос —", "а сколько в сумах?!"], F("Black", 82), (255, 255, 255), RED, colors=[YEL, (255, 255, 255)]), W / 2, 480)
    paste_c(c, rate_chart(1), W / 2, 850, 0.85)
    paste_c(c, character("shock", "up"), W / 2, 1280, 0.4)
    paste_c(c, pill(["My Capital · всё в сумах"], F("Black", 46), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1600)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    wash().convert("RGB").save(f"{OUT}/2026-12-12_carwash_cover.jpg", quality=92)
    dollar().convert("RGB").save(f"{OUT}/2026-12-12_dollar_cover.jpg", quality=92)
    print("ok")
