"""r2 17.12 (20:10, главный): «Тайный Санта: 30 учеников — а подарков 29?!» — сезонная ситуация класса, идея приложения, ~23 с.
29 подарков, без подарка — Озодбек → три причины → приложение: одно имя тайно + что любит → напоминание, 30/30 → CTA.
Usage: reel_santa.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("n1", "Тайный Санта в классе. 30 учеников, а подарков — 29?! И без подарка — я!", "O"),
        ("n2", "Один забыл купить. Двое вытянули одно имя. А Тимур вытянул… сам себя!", "L"),
        ("n3", "А если приложение? Каждый тайно получает одно имя. И видит, что этот человек любит!", "O"),
        ("n4", "Не купил? Придёт напоминание. 30 из 30 — никто не забыт!", "L"),
        ("n5", "Отправь другу, который собирает Тайного Санту в вашем классе!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_RED = radial((24, 6, 12), (176, 34, 50), cy=0.45, r=1050).convert("RGBA")
G_NGT = radial((8, 12, 30), (40, 70, 150), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SAD = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone"); HAP = character("happy", "up")
VIO = (150, 110, 255); COLS = [BLU, ORG, GRN, PINK, VIO]
_r = random.Random(17); FL = [(_r.random() * W, _r.random() * H, _r.uniform(3, 9), _r.uniform(60, 170), _r.random() * 6) for _ in range(90)]


def snow(c, t):
    o = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for x, y, r, v, p in FL:
        yy = (y + v * t) % H; xx = x + math.sin(t * 1.5 + p) * 24; d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 255, 255, 120))
    c.alpha_composite(o); return c


def gift(col, s=150, rib=(255, 226, 120), ghost=False):
    im = Image.new("RGBA", (150, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if ghost:
        d.rounded_rectangle([10, 46, 140, 152], 14, fill=(255, 255, 255, 36), outline=(255, 190, 190), width=6); center(d, 75, 98, "?", F("Black", 72), (255, 210, 210))
    else:
        d.rounded_rectangle([16, 70, 134, 152], 10, fill=col); d.rounded_rectangle([8, 44, 142, 78], 8, fill=tuple(min(255, v + 26) for v in col))
        d.rectangle([64, 44, 86, 152], fill=rib); d.ellipse([34, 10, 76, 48], outline=rib, width=10); d.ellipse([74, 10, 116, 48], outline=rib, width=10)
    return im.resize((s, int(160 * s / 150)), Image.LANCZOS)
GF = [gift(q) for q in COLS]; GH = gift(BLU, ghost=True)


def cap(s=260):
    """Колпак Санты (надевается на голову персонажа/ноутбука)"""
    im = Image.new("RGBA", (300, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(44, 160), (120, 30), (190, 14), (264, 96), (252, 120), (206, 84), (256, 160)], fill=(220, 40, 50)); d.ellipse([226, 84, 286, 144], fill=WHITE); d.rounded_rectangle([26, 146, 274, 200], 27, fill=WHITE)
    return im.resize((s, int(220 * s / 300)), Image.LANCZOS)


def person(c, im, x, y, sc):
    paste_c(c, im, x, y, sc); paste_c(c, cap(int(im.width * sc * .62)), x + 6, y - im.height * sc * .455)


def slip(name, col=RED, w=330):
    im = Image.new("RGBA", (w, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, 149], 18, fill=(255, 250, 232), outline=(224, 206, 160), width=4)
    center(d, w / 2, 34, "твой человек", F("SemiBold", 28), GREY); center(d, w / 2, 94, name, F("Black", 62), col); return im


def grid(c, n, y0, t=9, gap=.02):
    for i in range(30):
        a = .05 + i * gap
        if t > a: paste_c(c, GF[(i * 2 + i // 6) % 5] if i < n else GH, 130 + (i % 6) * 164, y0 + (i // 6) * 150, (.92 if i < n else 1 + .08 * math.sin(t * 8)) * pop((t - a) / .12))


def app(k):
    im, d = phone_frame("Тайный Санта", "7«Б» · 30 учеников", accent=RED)
    d.rounded_rectangle([40, 226, 580, 520], 34, fill=(220, 40, 50))
    if k < .34:
        center(d, 310, 300, "Твой человек", F("SemiBold", 34), (255, 220, 220)); center(d, 310, 400, "? ? ?", F("Black", 100), WHITE)
    else:
        center(d, 310, 290, "Твой человек", F("SemiBold", 34), (255, 220, 220)); center(d, 310, 374, "Малика", F("Black", 88), WHITE); center(d, 310, 466, "знаешь только ты", F("Bold", 32), YEL)
    if k > .58:
        d.text((44, 546), "Что любит", font=F("Black", 40), fill=INK)
        for i, (s, col) in enumerate([("Рисовать", PINK), ("Котиков", ORG), ("Горячий шоколад", VIO)]):
            if k > .62 + i * .07: d.rounded_rectangle([40, 610 + i * 108, 580, 704 + i * 108], 28, fill=col); center(d, 310, 657 + i * 108, s, F("Bold", 42), WHITE)
    if k > .85: card(d, 40, 950, 540, 112, "Договорились: подарок", "до 50 000 сум", col=GRN)
    return im


def s1(t, T):
    c = snow(G_RED.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["30 учеников —", "а подарков 29?!"], F("Black", 84), WHITE, (24, 24, 32, 255), colors=[WHITE, YEL]), W / 2 + sh, 290, pop((t + .12) / .28))
    grid(c, 29, 520, t + .5)
    z = max(0, min(1, (1.3 - t) / .3))  # первая секунда — герой крупно
    person(c, SAD, W / 2, 1370 - 250 * z + math.sin(t * 10) * 6, 0.42 + .34 * z)
    if t > T * .74: paste_c(c, pill(["А я?!"], F("Black", 70), INK, WHITE + (255,)), 850, 1260, pop((t - T * .74) / .15))
    return c


def s2(t, T):
    c = snow(G_NGT.copy(), t); k = t / T
    paste_c(c, pill(["Что пошло не так?"], F("Black", 78), WHITE, RED + (255,)), W / 2, 220, pop(t / .2))
    if k > .02: paste_c(c, GH, 200, 450, 1.2 * pop((k - .02) / .05)); paste_c(c, pill(["1. Забыл купить"], F("Black", 60), INK, WHITE + (255,)), 660, 450, pop((k - .02) / .05))
    if k > .3: paste_c(c, slip("Лола", PINK).rotate(6, expand=True, resample=Image.BICUBIC), 250, 690, pop((k - .3) / .05)); paste_c(c, slip("Лола", PINK).rotate(-5, expand=True, resample=Image.BICUBIC), 250, 830, pop((k - .36) / .05 if k > .36 else 0.01)); paste_c(c, pill(["2. Одно имя", "у двоих"], F("Black", 60), INK, WHITE + (255,)), 730, 755, pop((k - .3) / .05))
    if k > .62:
        paste_c(c, kid(ORG, "cry", hair=(40, 28, 24)), 180, 1100, 1.15 * pop((k - .62) / .05)); paste_c(c, slip("Тимур", RED), 480, 1150, pop((k - .7) / .05 if k > .7 else .01)); paste_c(c, pill(["3. Сам себя!"], F("Black", 60), INK, YEL + (255,)), 760, 1010, pop((k - .62) / .05))
    L = LAP[("wide", talking(t) and t < T - .4)]; paste_c(c, L, 800, 1390, 0.34); paste_c(c, cap(190), 810, 1390 - L.height * .17 - 24)
    return c


def s3(t, T):
    c = snow(rk.DARK.copy(), t); k = t / T
    paste_c(c, pill(["Одно имя — тайно.", "И что он любит"], F("Black", 72), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 240, pop(t / .25))
    paste_c(c, app(k), 630, 1000, 0.84, min(1, t / .3)); paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):
    c = snow(G_GRN.copy(), t); k = t / T
    if k < .42:
        paste_c(c, pill(["Не купил? Напомним"], F("Black", 76), WHITE, ORG + (255,)), W / 2, 250, pop(t / .2))
        if k > .08: paste_c(c, notif("Подарок для Малики?", "Тайный Санта · завтра обмен", "!", RED), W / 2, 500, 1.02 * pop((k - .08) / .05))
        if k > .24: paste_c(c, notif("Куплено ✓ 30 из 30", "Тайный Санта · 7«Б»", "✓", GRN), W / 2, 710, 1.02 * pop((k - .24) / .05))
        L = LAP[("smug", talking(t))]; paste_c(c, L, W / 2, 1180, 0.66); paste_c(c, cap(340), W / 2 + 10, 1180 - L.height * .33 - 50)
    else:
        u = t - T * .42
        paste_c(c, pill(["30 из 30 ✓"], F("Black", 110), WHITE, RED + (255,)), W / 2, 290, pop(u / .2)); grid(c, 30, 520, u + .3, .01)
        person(c, HAP, W / 2, 1370 - abs(math.sin(u * 7)) * 26, 0.42); paste_c(c, GF[3], 830, 1380, 1.3)
    return c


def s5(t, T):
    c = snow(rk.DARK.copy(), t); cta(c, ["Отправь другу,", "который собирает", "Тайного Санту"], t, WAVE, size=80); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/st_scenes", seed=617, frames=fr, tail=1.1)
