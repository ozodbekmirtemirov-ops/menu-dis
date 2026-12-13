"""Обложки 13.12 (JPEG 1080x1920, главное в центре 3:4): r1 «12 уроков — а было 9?!», r2 «5 контрольных?!». Usage: reel_covers_1213.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_tutor import big_num
from reel_week5 import test_card, TESTS
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def tutor():
    c = bg((170, 40, 50))
    paste_c(c, pill(["Заплатили за 12 уроков —", "а было 9?!"], F("Black", 66), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, big_num("12", "9"), W / 2, 780, 0.9)
    paste_c(c, character("shock", "up"), W / 2, 1210, 0.4)
    paste_c(c, pill(["Приложение для репетитора"], F("Black", 46), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

def week5():
    c = bg((60, 40, 140))
    paste_c(c, pill(["Воскресенье вечер —", "а на неделе 5 контрольных?!"], F("Black", 62), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    for i in range(3): paste_c(c, test_card(*TESTS[i]), W / 2, 700 + i * 140, 0.85)
    paste_c(c, character("shock", "up"), 820, 1260, 0.36)
    paste_c(c, pill(["My Week · неделя за минуту"], F("Black", 46), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tutor().convert("RGB").save(f"{OUT}/2026-12-13_tutor_cover.jpg", quality=92)
    week5().convert("RGB").save(f"{OUT}/2026-12-13_week5_cover.jpg", quality=92)
    print("ok")
