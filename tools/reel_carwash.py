"""r1 12.12 (12:40): «Суббота — а на мойке очередь 2 часа?!» — POV-ситуация + идея приложения для автомойки (онлайн-очередь), ~24 с.
Суббота, 12 машин впереди, мойщик «может, к обеду» → приложение: выбрал время, Click → «Ты 3-й, приезжай в 14:20, напомню за 15 мин»
→ «Отправь другу, у которого автомойка, а очередь до самой дороги».
Usage: reel_carwash.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("m1", "Суббота. Хотел помыть папину машину — а на мойке очередь на два часа?!", "O"),
        ("m2", "Двенадцать машин впереди. А мойщик: «Не знаю, может, к обеду».", "L"),
        ("m3", "А если приложение? Выбрал время, оплатил через Click — и приезжаешь к своей минуте.", "O"),
        ("m4", "Ты третий. Приезжай в 14:20. Напомню за 15 минут.", "L"),
        ("m5", "Отправь другу, у которого автомойка, а очередь — до самой дороги!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); BLU = (60, 150, 255); ORG = (255, 159, 10); CYAN = (60, 200, 230)
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((6, 10, 18), (30, 90, 160), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); SAD = character("sad", "down"); WAVE = character("happy", "wave"); PH = character("neutral", "phone")
CAR_COLS = [(230, 60, 70), (240, 240, 245), (60, 150, 255), (40, 40, 48), (200, 200, 210), (255, 159, 10)]


def car(col, w=300):
    h = int(w * .55); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([w * .2, h * .05, w * .78, h * .5], 30, fill=col)
    d.rounded_rectangle([w * .27, h * .12, w * .48, h * .42], 10, fill=(170, 210, 240))
    d.rounded_rectangle([w * .52, h * .12, w * .71, h * .42], 10, fill=(170, 210, 240))
    d.rounded_rectangle([0, h * .35, w - 1, h * .8], 30, fill=col)
    d.rectangle([w * .02, h * .5, w * .1, h * .6], fill=(255, 236, 160)); d.rectangle([w * .9, h * .5, w * .98, h * .6], fill=(255, 90, 90))
    for x in (w * .23, w * .77):
        d.ellipse([x - h * .2, h * .6, x + h * .2, h * 1.0 - 1], fill=(25, 25, 30)); d.ellipse([x - h * .09, h * .71, x + h * .09, h * .89], fill=(150, 150, 160))
    return im


def sign(w=560):
    im = Image.new("RGBA", (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 199], 30, fill=CYAN)
    f = F("Black", 72); tw, th, oy = text_size(d, "АВТОМОЙКА", f); d.text((w / 2 - tw / 2, 100 - th / 2 - oy), "АВТОМОЙКА", font=f, fill=(255, 255, 255))
    for i in range(5): d.ellipse([30 + i * 110, 150, 60 + i * 110, 180], fill=(255, 255, 255, 160))
    return im


def app(k=1.0, booked=False):
    im, d = phone_frame("Мойка · Юнусабад", "Суббота, 12 декабря", accent=CYAN)
    d.text((40, 230), "Выбери время", font=F("Black", 44), fill=(20, 20, 24))
    slots = ["13:00", "13:40", "14:20", "15:00", "15:40", "16:20"]
    busy = {"13:00", "13:40", "15:00"}
    for i, s in enumerate(slots[:max(1, int(k * 6 + .99))]):
        x = 40 + (i % 2) * 275; y = 300 + (i // 2) * 120
        sel = s == "14:20" and k > .6
        col = (225, 225, 232) if s in busy else (CYAN if sel else (255, 255, 255))
        d.rounded_rectangle([x, y, x + 255, y + 100], 26, fill=col, outline=(220, 220, 228), width=3)
        tc = (160, 160, 170) if s in busy else ((255, 255, 255) if sel else (20, 20, 24))
        f = F("Black", 44); tw, th, oy = text_size(d, s, f); d.text((x + 128 - tw / 2, y + 50 - th / 2 - oy), s, font=f, fill=tc)
    if k > .8:
        d.rounded_rectangle([40, 690, 580, 790], 28, fill=GRN)
        lab = "Оплачено · Click ✓" if booked else "Оплатить · Click"
        f = F("Black", 42); tw, th, oy = text_size(d, lab, f); d.text((310 - tw / 2, 740 - th / 2 - oy), lab, font=f, fill=(255, 255, 255))
    if booked:
        d.rounded_rectangle([40, 830, 580, 1100], 30, fill=(20, 20, 24))
        d.text((70, 856), "Твоя очередь", font=F("SemiBold", 32), fill=(170, 170, 180))
        d.text((70, 900), "Ты 3-й", font=F("Black", 70), fill=(120, 230, 140))
        d.text((70, 1000), "Приезжай в 14:20", font=F("Bold", 42), fill=(255, 255, 255))
    return im


def notif(text, sub, letter="М", col=CYAN, w=920):
    im = Image.new("RGBA", (w, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 179], 40, fill=(255, 255, 255, 250))
    d.rounded_rectangle([26, 34, 138, 146], 28, fill=col)
    tw, th, oy = text_size(d, letter, F("Black", 60)); d.text((82 - tw / 2, 90 - th / 2 - oy), letter, font=F("Black", 60), fill=(255, 255, 255))
    d.text((164, 30), sub, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((164, 80), text, font=F("Bold", 42), fill=(20, 20, 24))
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Суббота — а на мойке", "очередь 2 часа?!"], F("Black", 80), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 280, pop(t / .28))
    paste_c(c, sign(), 330, 560, 0.8, min(1, t / .2))
    for i in range(4):
        x = 300 + i * 190 - (t * 12) % 1
        paste_c(c, car(CAR_COLS[i]), 170 + i * 245, 830 + (i % 2) * 40, 0.75, min(1, (t - i * .15) / .2) if t > i * .15 else 0)
    paste_c(c, SH, 800, 1260 + math.sin(t * 10) * 6, 0.5)
    return c


def s2(t, T):  # 12 машин
    c = G_BLU.copy(); k = t / T
    n = min(12, int(1 + 11 * min(1, k / .6)))
    paste_c(c, pill([f"{n} машин впереди"], F("Black", 76), (255, 255, 255), PUR + (255,)), W / 2, 210, pop(t / .25))
    for i in range(n):
        x = 150 + (i % 4) * 260; y = 420 + (i // 4) * 190
        paste_c(c, car(CAR_COLS[i % 6]), x, y, 0.72)
    if k > .55: paste_c(c, pill(["«Может, к обеду…»"], F("Black", 64), (20, 20, 24), YEL + (255,)), W / 2, 1060, pop((k - .55) / .1))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 300, 1380, 0.3)
    paste_c(c, SAD, 800, 1370, 0.36)
    return c


def s3(t, T):  # приложение
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Онлайн-очередь"], F("Black", 72), (255, 255, 255), PUR + (255,)), W / 2, 210, pop(t / .25))
    paste_c(c, app(min(1, k / .8)), 620, 960, 0.85, min(1, t / .3))
    paste_c(c, PH, 190, 1300, 0.3)
    return c


def s4(t, T):  # ты 3-й
    c = G_GRN.copy(); k = t / T
    paste_c(c, app(1, booked=True), 620, 1040, 0.76)
    paste_c(c, pill(["Ты 3-й · 14:20 ✓"], F("Black", 76), (255, 255, 255), GRN + (255,)), W / 2, 200, pop(t / .25))
    if k > .45: paste_c(c, notif("Через 15 минут твоя очередь", "Мойка · 14:05"), W / 2, 400, 1, min(1, (k - .45) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 190, 1360, 0.28)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "у которого автомойка,", "а очередь до дороги"], F("Black", 74), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1020, 0.48)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1370, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1470, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/carwash_scenes", seed=521, frames=fr, tail=1.4)
