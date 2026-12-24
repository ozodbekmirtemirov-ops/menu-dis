"""r1 24.12 (12:40): «Сдал в химчистку 10 рубашек — а вернули 9?!» — «расследование» ноутбука-детектива + идея приложения для химчистки,
~19 с. Рубашки на вешалках 9/10 → квитанция без фото → приложение: каждая вещь с фото и QR-биркой, статусы → 10-я нашлась по бирке →
«Отправь другу, у которого химчистка». Usage: reel_himchistka.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_wardrobe import hat
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("h1", "Сдал в химчистку 10 рубашек — а вернули 9?!", "O"),
        ("h2", "В квитанции просто: «рубашки — 10». Ни фото, ни цвета. Где десятая — не докажешь.", "L"),
        ("h3", "В приложении химчистки каждая вещь с фото и QR-биркой: принято, чистится, готово.", "L"),
        ("h4", "Десятая нашлась по бирке за минуту! Отправь другу, у которого химчистка.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_BLU = radial((6, 12, 26), (30, 90, 190), cy=0.45, r=1050).convert("RGBA")
G_NOIR = radial((12, 10, 16), (90, 60, 130), cy=0.45, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave")
SH_COLS = [(250, 250, 252), (150, 200, 255), (255, 200, 200), (200, 235, 200), (240, 230, 180),
           (190, 190, 220), (255, 255, 255), (170, 220, 230), (230, 200, 240), (120, 170, 240)]
NAMES = ["белая", "голубая", "розовая", "мятная", "бежевая", "серая", "белая", "бирюзовая", "сиреневая", "синяя"]


def shirt(col, s=150, ghost=False):
    im = Image.new("RGBA", (s, int(s * 1.25)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = s / 150
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.line(P([(75, 0), (75, 18)]), fill=(200, 200, 210), width=int(4 * k)); d.arc([60 * k, -8 * k, 90 * k, 18 * k], 180, 360, fill=(200, 200, 210), width=int(4 * k))
    body = P([(20, 30), (55, 22), (75, 34), (95, 22), (130, 30), (150, 80), (125, 88), (122, 185), (28, 185), (25, 88), (0, 80)])
    if ghost:
        d.polygon(body, outline=(255, 255, 255), width=int(4 * k)); center(d, 75 * k, 110 * k, "?", F("Black", int(70 * k)), WHITE)
    else:
        d.polygon(body, fill=col, outline=(40, 40, 50), width=int(2 * k))
        d.polygon(P([(55, 22), (75, 34), (68, 48)]), fill=(255, 255, 255)); d.polygon(P([(95, 22), (75, 34), (82, 48)]), fill=(255, 255, 255))
        for i in range(4): d.ellipse(P([(72, 60 + i * 30), (78, 66 + i * 30)]), fill=(60, 60, 70))
    return im


def rack(t, n, ghost_last=True, s=150):
    im = Image.new("RGBA", (1040, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 10, 1040, 26], 8, fill=(190, 190, 200))
    for r in range(2):
        for j in range(5):
            i = r * 5 + j; x = 40 + j * 200; y = 20 + r * 250 if r == 0 else 270
            sw = math.sin(t * 3 + i) * 3
            if i < n: im.alpha_composite(shirt(SH_COLS[i], s).rotate(sw, resample=Image.BICUBIC, expand=False), (x, y))
            elif ghost_last: im.alpha_composite(shirt(None, s, ghost=True), (x, y))
    d.rounded_rectangle([0, 262, 1040, 278], 8, fill=(190, 190, 200))
    return im


def receipt():
    im = Image.new("RGBA", (560, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(0, 0), (560, 0), (560, 560)] + [(560 - i * 40 - 20, 600 if i % 2 == 0 else 560) for i in range(14)] + [(0, 560)]
    d.polygon(pts, fill=(250, 248, 240))
    d.text((40, 36), "ХИМЧИСТКА", font=F("Black", 46), fill=INK); d.text((40, 100), "Квитанция № 0412", font=F("SemiBold", 32), fill=GREY)
    for i in range(3): d.line([40, 170 + i * 4, 520, 170 + i * 4], fill=(220, 220, 226), width=1)
    d.text((40, 200), "Рубашки — 10 шт.", font=F("Black", 48), fill=INK)
    d.text((40, 290), "Фото: нет", font=F("Bold", 42), fill=RED); d.text((40, 350), "Цвет: нет", font=F("Bold", 42), fill=RED)
    d.text((40, 410), "Бирки: нет", font=F("Bold", 42), fill=RED)
    return im.rotate(4, expand=True, resample=Image.BICUBIC)


def det(c, x, y, sc, expr, on):
    L = LAP[(expr, on)]; paste_c(c, L, x, y, sc); paste_c(c, hat(int(L.width * sc * .52)), x, y - L.height * sc * .5)


def s1(t, T):
    c = G_BLU.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Сдал 10 рубашек —", "а вернули 9?!"], F("Black", 86), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 300, pop((t + .12) / .28))
    paste_c(c, rack(t, 9), W / 2, 830, 0.95)
    paste_c(c, pill(["9 / 10"], F("Black", 72), WHITE, RED + (255,)), 830, 1180, pop((t - .3) / .2))
    z = max(0, min(1, (1.2 - t) / .3))
    paste_c(c, SHK, W / 2 - 170 * (1 - z), 1420 - 60 * (1 - z) + math.sin(t * 10) * 6, 0.32 + .14 * z)
    return c


def s2(t, T):
    c = G_NOIR.copy(); k = t / T
    paste_c(c, pill(["Где десятая?"], F("Black", 80), WHITE, (0, 0, 0, 0), colors=[YEL]), W / 2, 250, pop(t / .25))
    paste_c(c, receipt(), W / 2 - 120, 760, 1.0, min(1, t / .3))
    det(c, 820, 1330, 0.36, "wide" if k < .5 else "smug", talking(t) and t < T - .3)
    if k > .55: paste_c(c, pill(["Не докажешь!"], F("Black", 56), WHITE, RED + (255,)), W / 2 - 120, 1150, pop((k - .55) / .08))
    return c


def app(k):
    im, d = phone_frame("Заказ № 0412", "10 рубашек · фото + QR", accent=BLU)
    st = ["принято", "чистится", "готово"]; stc = [GREY, ORG, GRN]
    stage = min(2, int(k * 3.2))
    for i in range(7):
        y = 220 + i * 100; d.rounded_rectangle([40, y, 580, y + 88], 22, fill=(244, 244, 248))
        im.alpha_composite(shirt(SH_COLS[i], 56), (56, y + 10))
        d.text((130, y + 10), f"№{i + 1}  {NAMES[i]}", font=F("Bold", 32), fill=INK)
        d.text((130, y + 50), st[stage], font=F("SemiBold", 26), fill=stc[stage])
        for a in range(3):  # мини-QR
            for b in range(3):
                if (a * 3 + b + i) % 2 == 0: d.rectangle([500 + a * 18, y + 18 + b * 18, 514 + a * 18, y + 32 + b * 18], fill=INK)
    if k > .7: card(d, 40, 940, 540, 112, "Готово", "10 из 10 ✓", col=GRN)
    return im


def s3(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Каждая вещь —", "фото и QR-бирка"], F("Black", 72), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 230, pop(t / .2))
    paste_c(c, app(k), 620, 1020, 0.82, min(1, t / .25))
    det(c, 190, 1480, 0.3, "smug", talking(t))
    return c


def stamp():
    im = Image.new("RGBA", (560, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 552, 182], 30, outline=GRN, width=12); center(d, 280, 95, "НАЙДЕНА", F("Black", 80), GRN)
    return im.rotate(-8, expand=True, resample=Image.BICUBIC)


def s4(t, T):
    c = G_BLU.copy(); k = t / T
    paste_c(c, rack(t, 10), W / 2, 700, 0.8)
    paste_c(c, pill(["10 / 10"], F("Black", 64), WHITE, GRN + (255,)), 840, 990, pop(t / .2))
    if t > .25: paste_c(c, stamp(), W / 2, 640, 1.0, pop((t - .25) / .2) if t < .6 else 1)
    if k > .35:
        paste_c(c, pill(["Отправь другу,", "у которого химчистка!"], F("Black", 64), WHITE, (0, 0, 0, 210), colors=[WHITE, YEL]), W / 2, 1180, pop((k - .35) / .12))
        paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), WHITE, PUR + (255,)), W / 2, 1360, pop((k - .45) / .12))
    paste_c(c, WAVE, 940, 1480, 0.26)
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4], OUT, os.path.dirname(os.path.abspath(OUT)) + "/him_scenes", seed=751, frames=fr, tail=0.8)
