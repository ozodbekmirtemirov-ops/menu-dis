"""r2 08.12 (20:10, главный): витрина My School «Повторение перед четвертной — а класс НЕ спит?!» (сезонная ситуация), ~22 с.
Крючок: герой в шоке, на доске «Повторение · 2-я четверть», класс тянет руки → учитель включил My School, QR → игра →
все темы четверти вопросами на время, рейтинг, задние парты → итоги у завуча и директора → «Отправь учителю, у которого скоро четвертная».
Usage: reel_school_quarter.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
from school_game_ui import qr, game_phone, admin_phone, class_row, ORG, GRN, BLU
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Повторение перед четвертной контрольной — а класс НЕ спит?! Я в шоке!", "O"),
        ("Учитель включил My School. На доске QR-код — и весь класс уже в игре.", "L"),
        ("Все темы четверти — вопросами на время. Даже задние парты рвутся в рейтинг!", "O"),
        ("А итоги класса видят завуч и директор — в своей админке.", "L"),
        ("Отправь учителю, у которого скоро четвертная!", "O")]
LINES = [(f"{VD}/q{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
CLASS = vgrad((40, 70, 60), (20, 36, 30)).convert("RGBA")
GLOW = radial((6, 10, 18), (30, 80, 160), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
RED = (220, 50, 50); YEL = (255, 236, 160)
SH = character("shock", "up"); HAPPY = character("happy", "up"); WAVE = character("happy", "wave")
QR = qr(380, seed=61)
TOPICS = ["Дроби", "Уравнения", "Проценты", "Площадь", "Графики"]

def board(c, title="Повторение · 2-я четверть"):
    d = ImageDraw.Draw(c); d.rounded_rectangle([90, 150, W - 90, 320], 24, fill=(30, 60, 45), outline=(150, 110, 70), width=14)
    tw, th, oy = text_size(d, title, F("Bold", 54)); d.text((W / 2 - tw / 2, 235 - th / 2 - oy), title, font=F("Bold", 54), fill=(220, 235, 225))

def zzz(t):
    im = Image.new("RGBA", (260, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for j in range(3):
        a = max(0, 1 - ((t * .8 + j * .33) % 1))
        d.text((20 + j * 70, 130 - j * 50), "z", font=F("Black", 60 + j * 12), fill=(200, 220, 255, int(255 * a)))
    return im

def s1(t, T):  # крючок
    c = CLASS.copy(); board(c)
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Повторение", "перед четвертной —", "а класс НЕ спит?!"], F("Black", 72), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2 + sh, 540, pop(t / .3))
    paste_c(c, SH, W / 2, 1060 + math.sin(t * 9) * 6, 0.46)
    paste_c(c, class_row(t / T * 1.3), W / 2, 1380, 0.85)
    if t < 1.2:
        z = zzz(t); paste_c(c, z, 870, 1170, 1, 1 - t / 1.2)
        paste_c(c, pill(["было: zzz…"], F("Black", 44), (255, 255, 255), (60, 60, 80, 255), pad=(26, 12)), 220, 1200, 1, 1 - t / 1.2)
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

def s3(t, T):  # темы четверти + рейтинг
    c = CLASS.copy(); k = t / T
    paste_c(c, pill(["Все темы четверти"], F("Black", 76), (20, 20, 24), YEL + (255,)), W / 2, 210, pop(t / .3))
    for i, tp in enumerate(TOPICS):
        if k > i * .08:
            col = [ORG, GRN, BLU, PUR, RED][i]
            paste_c(c, pill([("✓ " if k > .5 + i * .08 else "") + tp], F("Bold", 38), (255, 255, 255), col + (255,), pad=(22, 12)),
                    [200, 540, 880, 370, 710][i], [360, 360, 360, 460, 460][i], pop((k - i * .08) / .1))
    paste_c(c, game_phone(.8 + k * .3).crop((0, 860, 620, 1150)), W / 2, 720, 1.2, min(1, t / .3))
    paste_c(c, HAPPY, W / 2, 1110 + math.sin(t * 8) * 6, 0.4)
    paste_c(c, class_row(.3 + k * 1.2), W / 2, 1380, 0.85)
    return c

def s4(t, T):  # админка
    c = DARK.copy()
    paste_c(c, pill(["Итоги — у завуча", "и директора"], F("Black", 64), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 220, pop(t / .3))
    paste_c(c, admin_phone(t / (T * .75)), 420, 900, 0.8)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 870, 1290, 0.4)
    return c

def s5(t, T):  # CTA
    c = DARK.copy()
    paste_c(c, pill(["Отправь учителю,", "у которого скоро", "четвертная"], F("Black", 82), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 980, 0.52)
    if t > .5: paste_c(c, pill(["My School · Своё приложение? Пришлите ТЗ"], F("Bold", 40), (255, 255, 255), PUR + (255,)), W / 2, 1320, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1420, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/quarter_scenes", seed=449, frames=fr, tail=1.6)
