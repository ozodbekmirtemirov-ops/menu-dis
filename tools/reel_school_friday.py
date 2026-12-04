"""r2 04.12 (20:10, главный): витрина My School «Пятница, 6-й урок — а класс просит ЕЩЁ?!» (ожидание/реальность), ~22 с.
Ожидание: пятница, последний урок, все уже на выходных → реальность: учитель включил My School, QR на доске → игра,
рейтинг, «Ещё раунд!» → итоги у завуча и директора в админке → «Отправь учителю, у которого в пятницу 6-й урок».
Usage: reel_school_friday.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
from school_game_ui import qr, game_phone, admin_phone, class_row, ORG, GRN
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Пятница, шестой урок — а класс просит ЕЩЁ?! Я сам не поверил!", "O"),
        ("Учитель включил My School. На доске QR-код — класс сканирует и попадает в игру.", "L"),
        ("Вопросы на время, рейтинг класса — и все кричат: «Ещё раунд!»", "O"),
        ("А итоги класса видят завуч и директор — в своей админке.", "L"),
        ("Отправь учителю, у которого в пятницу шестой урок!", "O")]
LINES = [(f"{VD}/f{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
CLASS = vgrad((40, 70, 60), (20, 36, 30)).convert("RGBA")
GLOW = radial((14, 10, 6), (140, 80, 10), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
RED = (220, 50, 50); YEL = (255, 236, 160)
SH = character("shock", "up"); HAPPY = character("happy", "up"); WAVE = character("happy", "wave")
QR = qr(380, seed=53)

def board(c, title="Пятница · 6-й урок · 14:30"):
    d = ImageDraw.Draw(c); d.rounded_rectangle([90, 160, W - 90, 330], 24, fill=(30, 60, 45), outline=(150, 110, 70), width=14)
    d.text((140, 210), title, font=F("Bold", 50), fill=(220, 235, 225))

def shout(txt, col=ORG):
    return pill([txt], F("Black", 50), (255, 255, 255), col + (255,), pad=(30, 16))
SHOUTS = [shout("Ещё раунд!"), shout("Ещё!", GRN), shout("Не уходим!", PUR)]

def s1(t, T):  # крючок: шок + класс тянет руки
    c = CLASS.copy(); board(c)
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Пятница, 6-й урок —", "а класс просит ЕЩЁ?!"], F("Black", 78), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 520, pop(t / .3))
    paste_c(c, SH, W / 2, 1000 + math.sin(t * 9) * 6, 0.5)
    paste_c(c, class_row(t / T * 1.3), W / 2, 1380, 0.85)
    for i, s in enumerate(SHOUTS):
        if t > .6 + i * .35: paste_c(c, s, [240, 840, 540][i], [1180, 1160, 1250][i], pop((t - .6 - i * .35) / .25))
    return c

def s2(t, T):  # QR -> игра
    c = GLOW.copy(); k = t / T
    paste_c(c, pill(["Учитель включил My School"], F("Black", 62), (255, 255, 255), GRN + (255,)), W / 2, 230, pop(t / .3))
    if k < .45:
        paste_c(c, QR, W / 2, 700, 1.0, min(1, t / .3))
        d = ImageDraw.Draw(c); y = 525 + int(350 * ((t * 1.4) % 1))
        d.rectangle([345, y, 735, y + 8], fill=(255, 70, 70))
        paste_c(c, pill(["QR на доске → весь класс в игре"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1010)
    else:
        paste_c(c, game_phone((k - .45) / .45).crop((0, 0, 620, 860)), W / 2, 720, 0.82, min(1, (k - .45) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 870, 1290, 0.36)
    paste_c(c, class_row(k * 1.2), 430, 1360, 0.62)
    return c

def s3(t, T):  # рейтинг + «Ещё раунд!»
    c = CLASS.copy(); k = t / T
    paste_c(c, pill(["«Ещё раунд!»"], F("Black", 92), (20, 20, 24), YEL + (255,)), W / 2, 250, pop(t / .3))
    paste_c(c, game_phone(.8 + k * .3).crop((0, 860, 620, 1150)), W / 2, 590, 1.25, min(1, t / .3))
    paste_c(c, HAPPY, W / 2, 1050 + math.sin(t * 8) * 6, 0.45)
    paste_c(c, class_row(.3 + k * 1.2), W / 2, 1360, 0.85)
    return c

def s4(t, T):  # админка
    c = DARK.copy()
    paste_c(c, pill(["Итоги — у завуча", "и директора"], F("Black", 64), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 220, pop(t / .3))
    paste_c(c, admin_phone(t / (T * .75)), 420, 900, 0.8)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 870, 1290, 0.4)
    return c

def s5(t, T):  # CTA
    c = DARK.copy()
    paste_c(c, pill(["Отправь учителю,", "у которого в пятницу", "6-й урок"], F("Black", 82), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 980, 0.52)
    if t > .5: paste_c(c, pill(["My School · Своё приложение? Пришлите ТЗ"], F("Bold", 40), (255, 255, 255), PUR + (255,)), W / 2, 1320, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1420, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/fri_scenes", seed=379, frames=fr, tail=1.6)
