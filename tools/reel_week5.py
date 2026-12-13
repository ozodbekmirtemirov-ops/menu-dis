"""r2 13.12 (20:10, ВС): «Воскресенье вечер — а на неделе 5 контрольных?!» — ситуация последней недели четверти + витрина My Week, ~21 с.
5 контрольных + ёлка в пятницу → My Week раскладывает неделю за минуту (что повторить сегодня/завтра) + напоминание утром
→ «Отправь однокласснику, у которого тоже 5 контрольных». Usage: reel_week5.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("w1", "Воскресенье вечер. А на неделе — пять контрольных?!", "O"),
        ("w2", "Алгебра, физика, диктант, история, английский. И ёлка в пятницу.", "L"),
        ("w3", "Спокойно. Открываю My Week — и раскладываю неделю за минуту.", "O"),
        ("w4", "Сегодня — алгебра. Завтра — физика. Утром напомню.", "L"),
        ("w5", "Отправь однокласснику, у которого тоже пять контрольных!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50)
NIGHT = vgrad((10, 12, 34), (40, 22, 70)).convert("RGBA")
BLUE = radial((10, 10, 16), (20, 70, 140), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("happy", "phone"); UP = character("happy", "up"); WAVE = character("happy", "wave"); SAD = character("sad", "down")
TESTS = [("Пн", "Алгебра", (255, 190, 60)), ("Вт", "Физика", (60, 150, 255)), ("Ср", "Диктант", (255, 120, 160)),
         ("Чт", "История", (170, 110, 255)), ("Пт", "Английский", (52, 199, 89))]
PLAN = [("Сегодня", "Повторить алгебру", (255, 190, 60)), ("Пн", "Физика: формулы", (60, 150, 255)),
        ("Вт", "Диктант: правила", (255, 120, 160)), ("Ср", "История: даты", (170, 110, 255)), ("Чт", "Английский: слова", (52, 199, 89))]


def test_card(day, subj, col, w=860):
    im = Image.new("RGBA", (w, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 129], 34, fill=(255, 255, 255, 245))
    d.rounded_rectangle([24, 22, 144, 108], 24, fill=col)
    f = F("Black", 44); tw, th, oy = text_size(d, day, f); d.text((84 - tw / 2, 65 - th / 2 - oy), day, font=f, fill=(255, 255, 255))
    d.text((176, 34), "Контрольная · " + subj, font=F("Bold", 46), fill=(20, 20, 24))
    return im


def tree(s=1.0):
    w = int(260 * s); h = int(320 * s); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (y0, y1, ww) in enumerate(((0.1, 0.45, .5), (0.3, 0.7, .7), (0.5, 0.9, .95))):
        d.polygon([(w / 2, h * y0), (w / 2 - w * ww / 2, h * y1), (w / 2 + w * ww / 2, h * y1)], fill=(40, 160, 80))
    d.rectangle([w * .43, h * .9, w * .57, h - 1], fill=(120, 70, 30))
    d.regular_polygon((w / 2, h * .08, w * .07), 5, fill=(255, 220, 60))
    for x, y, c in ((.4, .55, RED), (.6, .65, YEL), (.35, .8, (60, 150, 255)), (.65, .82, RED)):
        d.ellipse([w * x - 9 * s, h * y - 9 * s, w * x + 9 * s, h * y + 9 * s], fill=c)
    return im


def week_phone(n, active=None):
    im, d = phone_frame("MY WEEK", "Неделя 14 – 20 декабря")
    for i, dy in enumerate(rk.DAYS):
        x = 54 + i * 74; act = i == active
        d.rounded_rectangle([x, 220, x + 62, 300], 20, fill=(20, 20, 24) if act else (234, 234, 240))
        f = F("SemiBold", 26); tw, th, oy = text_size(d, dy, f)
        d.text((x + 31 - tw / 2, 246 - oy), dy, font=f, fill=(255, 255, 255) if act else (90, 90, 100))
    for i, (dy, s, col) in enumerate(PLAN[:n]):
        y = 330 + i * 140
        d.rounded_rectangle([40, y, 580, y + 124], 28, fill=(255, 255, 255), outline=(230, 230, 236), width=2)
        d.rounded_rectangle([62, y + 22, 72, y + 102], 5, fill=col)
        d.text((94, y + 16), dy, font=F("SemiBold", 26), fill=(150, 150, 160))
        d.text((94, y + 54), s, font=F("Bold", 34), fill=(20, 20, 24))
        d.ellipse([510, y + 40, 552, y + 82], outline=(200, 200, 210), width=5)
    if n >= 5:
        d.rounded_rectangle([40, 1050, 580, 1120], 26, fill=(20, 20, 24))
        f = F("Bold", 30); s = "Пт — ёлка 🎄 · свободно"; s = "Пт — ёлка · свободно"; tw, th, oy = text_size(d, s, f)
        d.text((310 - tw / 2, 1085 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    return im


def notif(a, b):
    im = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 199], 40, fill=(255, 255, 255, 250))
    paste_c(im, rk.app_icon(96), 78, 100)
    d.text((150, 34), a, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((150, 86), b, font=F("Black", 44), fill=(20, 20, 24))
    return im


def s1(t, T):  # крючок
    c = NIGHT.copy(); sh = math.sin(t * 40) * 9 if t < .8 else 0
    paste_c(c, pill(["ВС · вечер"], F("Black", 100), YEL, (0, 0, 0, 0)), W / 2, 230)
    paste_c(c, pill(["На неделе —", "5 контрольных?!"], F("Black", 84), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 480, pop(t / .3))
    paste_c(c, pill(["5"], F("Black", 300), (255, 120, 120), (0, 0, 0, 0)), 230, 860, pop((t - .3) / .3) if t > .3 else 0)
    paste_c(c, SH, 660, 1180 + math.sin(t * 10) * 6, 0.66)
    return c


def s2(t, T):  # список
    c = G_RED.copy(); k = t / T
    n = min(5, int(k / .75 * 5) + 1)
    for i in range(n): paste_c(c, test_card(*TESTS[i]), W / 2, 260 + i * 160, 1, min(1, (k * 6.6 - i)))
    if k > .78: paste_c(c, tree(), 200, 1150, 1, min(1, (k - .78) / .1))
    if k > .78: paste_c(c, pill(["+ ёлка в пятницу"], F("Black", 54), (20, 20, 24), YEL + (255,)), 600, 1080, pop((k - .78) / .1))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 880, 1330, 0.26)
    paste_c(c, SAD, 580, 1320, 0.26)
    return c


def s3(t, T):  # раскладываю
    c = BLUE.copy(); n = min(5, int(t / (T * .85) * 5) + 1)
    paste_c(c, pill(["Неделя за минуту"], F("Black", 72), (255, 255, 255), PUR + (255,)), W / 2, 200, pop(t / .25))
    paste_c(c, week_phone(n, 6), 400, 1000, 0.85)
    paste_c(c, PH, 890, 1300, 0.38)
    return c


def s4(t, T):  # напоминание
    c = BLUE.copy()
    paste_c(c, week_phone(5), 400, 1060, 0.78)
    if t > T * .35: paste_c(c, notif("My Week · Пн 07:30", "Сегодня: физика!"), W / 2, 230 - 40 * (1 - ease((t - T * .35) / .3)), 1, min(1, (t - T * .35) / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 890, 1350, 0.26)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь однокласснику,", "у которого тоже", "5 контрольных"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1000, 0.52)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 44), (255, 255, 255), PUR + (255,)), W / 2, 1370, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1470, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/week5_scenes", seed=547, frames=fr, tail=1.4)
