"""r2 01.12 (20:10, главный): витрина My School «Учитель: „Достаньте телефоны!“» ~21 с.
Учитель сам просит достать телефоны → на доске QR → класс сканирует → игра-урок, рейтинг, стараются даже задние парты →
итоги видят завуч и директор в админке. Повод переслать: «Отправь учителю, который отбирает телефоны».
Usage: reel_school_phones.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
from school_game_ui import qr, game_phone, admin_phone, class_row, ORG, GRN
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Учитель зашёл и сказал: «Достаньте телефоны!» Я думал, это шутка.", "O"),
        ("Не шутка. На доске QR-код — весь класс сканирует и попадает в игру.", "L"),
        ("Вопросы на время, рейтинг класса… Даже задние парты стараются!", "O"),
        ("А результаты класса видят завуч и директор — в своей админке.", "L"),
        ("Отправь учителю, который отбирает телефоны!", "O")]
LINES = [(f"{VD}/c{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
CLASS = vgrad((40, 70, 60), (20, 36, 30)).convert("RGBA")
GLOW = radial((14, 10, 6), (140, 80, 10), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
RED = (220, 50, 50); YEL = (255, 236, 160)
SH = character("shock", "up"); HAPPY = character("happy", "up"); WAVE = character("happy", "wave")
QR = qr(380, seed=41)

def board(c, title="Информатика · 7 «А»", body=""):
    d = ImageDraw.Draw(c); d.rounded_rectangle([90, 200, W - 90, 560], 24, fill=(30, 60, 45), outline=(150, 110, 70), width=16)
    d.text((140, 236), title, font=F("Bold", 44), fill=(220, 235, 225))
    if body: d.text((140, 330), body, font=F("Black", 68), fill=(255, 255, 255))

def mini_phone(col=(70, 90, 170)):
    im = Image.new("RGBA", (90, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 89, 159], 18, fill=(25, 25, 30)); d.rounded_rectangle([7, 7, 82, 152], 13, fill=col)
    return im
MP = mini_phone()

def s1(t, T):  # крючок
    c = CLASS.copy(); board(c, body="Телефоны — на стол!")
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Учитель:", "«Достаньте телефоны!»"], F("Black", 74), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2 + sh, 730, pop(t / .3))
    paste_c(c, SH, W / 2, 1090 + math.sin(t * 9) * 6, 0.5)
    paste_c(c, class_row(0), W / 2, 1370, 0.85)
    for i in range(5):
        if t > .4 + i * .18: paste_c(c, MP, W / 2 - 400 + i * 170 + 40, 1500 - min(1, (t - .4 - i * .18) / .25) * 50, 0.8)
    return c

def s2(t, T):  # QR -> игра
    c = GLOW.copy(); k = t / T
    paste_c(c, pill(["QR на доске → игра"], F("Black", 66), (255, 255, 255), GRN + (255,)), W / 2, 230, pop(t / .3))
    if k < .45:
        paste_c(c, QR, W / 2, 700, 1.0, min(1, t / .3))
        d = ImageDraw.Draw(c); y = 525 + int(350 * ((t * 1.4) % 1))
        d.rectangle([345, y, 735, y + 8], fill=(255, 70, 70))
        paste_c(c, pill(["Сканирует весь класс"], F("Black", 56), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1010)
    else:
        paste_c(c, game_phone((k - .45) / .45).crop((0, 0, 620, 860)), W / 2, 720, 0.82, min(1, (k - .45) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 870, 1290, 0.36)
    paste_c(c, class_row(k * 1.2), 430, 1360, 0.62)
    return c

def s3(t, T):  # рейтинг, задние парты
    c = CLASS.copy(); k = t / T
    paste_c(c, pill(["Даже задние парты", "стараются!"], F("Black", 72), (20, 20, 24), YEL + (255,)), W / 2, 260, pop(t / .3))
    paste_c(c, game_phone(.8 + k * .3).crop((0, 860, 620, 1150)), W / 2, 600, 1.25, min(1, t / .3))
    paste_c(c, class_row(.3 + k * 1.2), W / 2, 1360, 0.85)
    paste_c(c, HAPPY, W / 2, 1060 + math.sin(t * 8) * 6, 0.45)
    return c

def s4(t, T):  # админка
    c = DARK.copy()
    paste_c(c, pill(["Итоги — у завуча", "и директора"], F("Black", 64), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 220, pop(t / .3))
    paste_c(c, admin_phone(t / (T * .75)), 420, 900, 0.8)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 870, 1290, 0.4)
    return c

def s5(t, T):  # CTA
    c = DARK.copy()
    paste_c(c, pill(["Отправь учителю,", "который отбирает", "телефоны"], F("Black", 84), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 980, 0.52)
    if t > .5: paste_c(c, pill(["My School · Своё приложение? Пришлите ТЗ"], F("Bold", 40), (255, 255, 255), PUR + (255,)), W / 2, 1320, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1420, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/phones_scenes", seed=307, frames=fr, tail=1.6)
