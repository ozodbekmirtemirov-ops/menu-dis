"""r2 10.12 (20:10, главный): «23:58. У друга ДР — а я забыл?!» — узнаваемая ситуация + витрина My Week, ~23 с.
23:58 вспомнил про ДР лучшего друга → ноутбук: 2 минуты, пиши! → успел в 23:59 (в прошлом году — 00:47, не успел)
→ My Week: дни рождения, за день — напоминание про подарок, утром — позвонить → «Отправь другу, который всегда забывает про ДР».
Usage: reel_birthday.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("d1", "23:58. У лучшего друга день рождения — а я забыл?!", "O"),
        ("d2", "Две минуты до полуночи! Пиши поздравление, быстро!", "L"),
        ("d3", "Успел… А в прошлом году — не успел. Больше так не хочу.", "O"),
        ("d4", "Добавь дни рождения в My Week: за день — напоминание про подарок, утром — позвонить.", "L"),
        ("d5", "Отправь другу, который всегда забывает про дни рождения!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); PINK = (255, 90, 140); BLU = (60, 150, 255); ORG = (255, 159, 10)
G_NIGHT = radial((6, 6, 16), (40, 40, 140), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_PINK = radial((16, 8, 12), (170, 50, 110), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("neutral", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")
SAD = character("sad", "down")


def clock(s, col=(255, 255, 255), w=760):
    im = Image.new("RGBA", (w, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 299], 60, fill=(20, 20, 30, 240), outline=(255, 255, 255, 40), width=4)
    f = F("Black", 210); tw, th, oy = text_size(d, s, f); d.text((w / 2 - tw / 2, 150 - th / 2 - oy), s, font=f, fill=col)
    return im


def bubble(text, t_str, sent=False, w=860, col=PUR):
    f = F("Bold", 46); im = Image.new("RGBA", (w, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 169], 44, fill=col + (255,) if sent else (255, 255, 255, 250))
    d.text((44, 30), text, font=f, fill=(255, 255, 255) if sent else (20, 20, 24))
    tc = (220, 220, 255) if sent else (140, 140, 150)
    d.text((w - 200, 108), t_str + ("  ✓✓" if sent else ""), font=F("SemiBold", 30), fill=tc)
    return im


def notif(text, sub, letter="7", col=BLU, w=900):
    im = Image.new("RGBA", (w, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 179], 40, fill=(255, 255, 255, 250))
    d.rounded_rectangle([26, 34, 138, 146], 28, fill=col)
    tw, th, oy = text_size(d, letter, F("Black", 60)); d.text((82 - tw / 2, 90 - th / 2 - oy), letter, font=F("Black", 60), fill=(255, 255, 255))
    d.text((164, 30), sub, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((164, 80), text, font=F("Bold", 42), fill=(20, 20, 24))
    return im


def myweek(k=1.0):
    im, d = phone_frame("My Week", "Дни рождения", accent=BLU)
    rows = [("Друг · 10 декабря", "Подарок — за день ✓", PINK), ("Мама · 3 марта", "Цветы + торт", ORG),
            ("Учительница · 15 января", "Открытка от класса", GRN), ("Брат · 22 июля", "Позвонить утром", BLU)]
    n = max(1, int(k * len(rows) + .99))
    for i, (a, b, col) in enumerate(rows[:n]):
        card(d, 40, 240 + i * 160, 540, 140, a, b, col=col)
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["У друга ДР —", "а я забыл?!"], F("Black", 100), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 290, pop(t / .28))
    paste_c(c, clock("23:58"), W / 2, 640, 0.9, min(1, t / .2))
    paste_c(c, SH, W / 2, 1270 + math.sin(t * 10) * 6, 0.52)
    return c


def s2(t, T):  # ноутбук торопит
    c = G_NIGHT.copy(); k = t / T
    paste_c(c, pill(["2 минуты!", "Пиши, быстро!"], F("Black", 84), (20, 20, 24), YEL + (255,), colors=[RED, (20, 20, 24)]), W / 2, 270, pop(t / .25))
    paste_c(c, clock("23:58" if k < .7 else "23:59", col=YEL if k >= .7 else (255, 255, 255)), W / 2, 590, 0.75)
    txt = "С днём рождения, бро!"; n = int(len(txt) * min(1, k / .8))
    paste_c(c, bubble(txt[:n] + ("|" if int(t * 4) % 2 else ""), "23:59"), W / 2, 850, 1, min(1, t / .2))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1310, 0.42)
    return c


def s3(t, T):  # успел / прошлый год
    c = G_PINK.copy(); k = t / T
    paste_c(c, pill(["Успел!"], F("Black", 96), (255, 255, 255), GRN + (255,)), W / 2, 240, pop(t / .25))
    paste_c(c, bubble("С днём рождения, бро!", "23:59", sent=True), W / 2, 450, 1)
    if k > .35:
        a = min(1, (k - .35) / .1)
        paste_c(c, pill(["В прошлом году: 00:47 ✗"], F("Black", 58), (255, 255, 255), RED + (255,)), W / 2, 680, pop((k - .35) / .1))
    paste_c(c, HAP if k < .35 else SAD, W / 2, 1260, 0.46)
    return c


def s4(t, T):  # My Week
    c = DARK.copy(); k = t / T
    paste_c(c, myweek(min(1, k / .5)), 640, 880, 0.88, min(1, t / .3))
    paste_c(c, pill(["Все ДР — в My Week"], F("Black", 66), (255, 255, 255), PUR + (255,)), W / 2, 230, pop(t / .25))
    if .35 < k <= .7: paste_c(c, notif("Завтра ДР друга: подарок!", "My Week · 9 декабря, 18:00"), W / 2, 420, 1, min(1, (k - .35) / .1))
    if k > .7: paste_c(c, notif("Сегодня ДР друга: позвони!", "My Week · 10 декабря, 08:00", col=PINK), W / 2, 420, 1, min(1, (k - .7) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 200, 1250, 0.3)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "который всегда", "забывает про ДР"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1000, 0.5)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/bday_scenes", seed=487, frames=fr, tail=1.4)
