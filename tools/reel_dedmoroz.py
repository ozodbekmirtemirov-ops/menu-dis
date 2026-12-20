"""r2 20.12 (20:10, главный): «31 декабря, 19:00: Дед Мороз один — а квартир 5?!» — сезонная ситуация + идея приложения для аниматоров, ~20 с.
Ночь, 5 окон ждут, Дед Мороз один → тетрадка: 5 заказов «на 19:00» → приложение: семья выбирает свободное время, маршрут по адресам строится сам →
предоплата Click + «Дед Мороз уже едет» → CTA «Отправь другу, который в декабре подрабатывает Дедом Морозом».
Usage: reel_dedmoroz.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_santa import snow
sys.argv = _a
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("d1", "31 декабря, 19:00: Дед Мороз один — а квартир пять?!", "O"),
        ("d2", "Все заказали «на семь». А записано всё — в одной тетрадке.", "L"),
        ("d3", "А если приложение для аниматоров? Семья сама выбирает свободное время, а маршрут строится сам.", "O"),
        ("d4", "Предоплата — через Click. А за час родителям: «Дед Мороз уже едет».", "L"),
        ("d5", "Отправь другу, который в декабре подрабатывает Дедом Морозом!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NGT = radial((6, 10, 28), (40, 70, 170), cy=0.45, r=1050).convert("RGBA")
G_RED = radial((24, 6, 12), (176, 34, 50), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
SKIN = (244, 204, 172)
DIST = ["Юнусабад", "Чиланзар", "Сергели", "Мирзо-Улугбек", "Яккасарай"]


def ded(s=300, mood="ok"):
    """Простой Дед Мороз (наш, нарисован кодом): красная шуба, белая борода, мешок"""
    im = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([196, 210, 296, 330], fill=(150, 90, 50)); d.ellipse([226, 196, 266, 226], fill=(120, 70, 40))
    d.polygon([(70, 180), (230, 180), (260, 410), (40, 410)], fill=(210, 36, 46)); d.rectangle([40, 384, 260, 410], fill=WHITE)
    d.rectangle([140, 180, 160, 410], fill=WHITE)
    d.polygon([(80, 70), (150, 0), (220, 70)], fill=(210, 36, 46)); d.ellipse([136, -10, 166, 20], fill=WHITE)
    d.rounded_rectangle([70, 60, 230, 92], 16, fill=WHITE)
    d.ellipse([92, 76, 208, 184], fill=SKIN)
    d.ellipse([78, 130, 222, 260], fill=WHITE); d.ellipse([112, 120, 188, 156], fill=WHITE)
    for x in (128, 172): d.ellipse([x - 8, 108, x + 8, 126], fill=(40, 30, 30))
    d.ellipse([140, 124, 160, 144], fill=(240, 140, 130))
    if mood == "panic":
        d.ellipse([132, 158, 168, 196], fill=(120, 40, 40)); d.ellipse([226, 80, 250, 112], fill=(120, 190, 255))
    else: d.arc([126, 150, 174, 184], 20, 160, fill=(150, 60, 60), width=5)
    return im.resize((s, int(420 * s / 300)), Image.LANCZOS)


def house(t, lit):
    im = Image.new("RGBA", (980, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([90, 40, 890, 760], fill=(46, 52, 78))
    for r in range(4):
        for col in range(5):
            x, y = 130 + col * 152, 80 + r * 170; on = (r, col) in lit
            d.rectangle([x, y, x + 110, y + 120], fill=(255, 214, 120) if on else (30, 34, 54))
            if on and math.sin(t * 5 + col + r) > -.2: center(d, x + 55, y + 60, "?", F("Black", 70), RED)
    return im
LIT = [(0, 1), (1, 3), (2, 0), (2, 4), (3, 2)]


def s1(t, T):
    c = snow(G_NGT.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["1 Дед Мороз —", "а квартир 5?!"], F("Black", 90), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 280, pop((t + .12) / .28))
    paste_c(c, pill(["31.12 · 19:00"], F("Black", 56), INK, YEL + (255,)), W / 2, 470, pop((t - .3) / .2))
    paste_c(c, house(t, LIT), W / 2, 1150, 1, min(1, t / .3))
    z = max(0, min(1, (1.0 - t) / .3))
    paste_c(c, ded(240, "panic"), 860 + math.sin(t * 9) * 30, 1330, 1, min(1, max(0, (t - .4) / .2)))
    paste_c(c, SHK, W / 2 - 300 * (1 - z), 860 + 440 * (1 - z) + math.sin(t * 10) * 6, 0.32 + .40 * z)
    return c


def book(k):
    im = Image.new("RGBA", (860, 820), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 819], 24, fill=(250, 246, 226)); d.rectangle([0, 0, 70, 819], fill=(220, 70, 70))
    for y in range(140, 820, 110): d.line([90, y, 840, y], fill=(170, 200, 230), width=3)
    d.text((110, 40), "Заказы · 31 декабря", font=F("Black", 50), fill=(50, 50, 110))
    for i, dist in enumerate(DIST):
        if k > .08 + i * .12:
            y = 160 + i * 110; d.text((110, y), dist, font=F("Bold", 44), fill=(40, 40, 110)); d.text((640, y), "19:00", font=F("Black", 48), fill=RED)
    return im.rotate(2, expand=True, resample=Image.BICUBIC)


def s2(t, T):
    c = G_RED.copy(); k = t / T
    paste_c(c, pill(["Все — «на семь»"], F("Black", 80), WHITE, (24, 24, 32, 255)), W / 2, 230, pop(t / .2))
    paste_c(c, book(k), W / 2, 820, pop(t / .25))
    if k > .72: paste_c(c, pill(["5 × 19:00 ?!"], F("Black", 76), INK, YEL + (255,)), 380, 1360, pop((k - .72) / .08))
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 870, 1420, 0.36)
    return c


SLOTS = [("17:00", "Сергели"), ("18:00", "Чиланзар"), ("19:00", "Яккасарай"), ("20:00", "Юнусабад"), ("21:00", "Мирзо-Улугбек")]


def app(k):
    im, d = phone_frame("Дед Мороз · 31.12", "выберите свободное время", accent=RED)
    for i, (tm, dist) in enumerate(SLOTS):
        y = 220 + i * 118; ok = k > .1 + i * .1
        d.rounded_rectangle([40, y, 580, y + 100], 26, fill=(255, 255, 255) if not ok else (236, 248, 240), outline=(226, 226, 234), width=2)
        d.text((70, y + 22), tm, font=F("Black", 44), fill=INK)
        d.text((230, y + 30), dist if ok else "свободно", font=F("SemiBold", 34), fill=GRN if ok else GREY)
    if k > .6:  # маршрут
        y0 = 830; d.rounded_rectangle([40, y0, 580, y0 + 300], 30, fill=(226, 236, 250))
        pts = [(100, y0 + 230), (200, y0 + 110), (320, y0 + 200), (430, y0 + 90), (520, y0 + 180)]
        n = min(5, 1 + int((k - .6) / .07))
        for a, b in zip(pts[:n - 1], pts[1:n]): d.line([a, b], fill=RED, width=8)
        for i, (x, y) in enumerate(pts[:n]): d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=RED); center(d, x, y, str(i + 1), F("Black", 26), WHITE)
        d.text((60, y0 + 14), "Маршрут построен", font=F("Bold", 30), fill=(40, 70, 140))
    return im


def s3(t, T):
    c = snow(G_NGT.copy(), t); k = t / T
    paste_c(c, pill(["Каждой семье — своё время"], F("Black", 66), WHITE, RED + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, app(k), 650, 1010, 0.84, min(1, t / .3)); paste_c(c, PH, 170, 1340, 0.3)
    return c


def payc(k):
    im = Image.new("RGBA", (900, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 299], 44, fill=(255, 255, 255, 250))
    d.text((40, 30), "Предоплата · Дед Мороз", font=F("Bold", 40), fill=GREY)
    ok = k > .2; d.rounded_rectangle([40, 120, 860, 260], 34, fill=(0, 170, 240) if ok else (232, 232, 238))
    center(d, 450, 190, "Click ✓ Оплачено" if ok else "Оплатить через Click", F("Black", 50), WHITE if ok else GREY)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, payc(k), W / 2, 420, pop(t / .25))
    if k > .42: paste_c(c, notif("Дед Мороз уже едет! Будет в 19:00", "За час до визита · Яккасарай", "🎅" if False else "!", RED, w=980), W / 2, 760, pop((k - .42) / .07))
    if k > .5:
        paste_c(c, ded(300), 330 + 60 * min(1, (k - .5) / .3), 1300, 1, min(1, (k - .5) / .1))
        paste_c(c, character("happy", "up"), 790, 1260, 0.5, min(1, (k - .55) / .1))
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь другу,", "который в декабре", "подрабатывает", "Дедом Морозом"], t, WAVE, size=70)
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/ded_scenes", seed=683, frames=fr, tail=1.1)
