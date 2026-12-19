"""r2 19.12 (20:10, главный): «Новый год у друзей: 4 оливье — а хлеба нет?!» — ситуация компании + идея приложения для праздника, ~20 с.
Стол: 4 миски оливье, место хлеба пустое → чат: «я что-нибудь принесу» ×4 → приложение: список (салаты/хлеб/напитки/мандарины),
взял — галочка → деньги на стол через Click, 7/8, напоминание → CTA «Отправь другу, который собирает всех на Новый год».
Usage: reel_olivie.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_santa import snow
sys.argv = _a
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("b1", "Новый год у друзей: 4 оливье — а хлеба нет?!", "O"),
        ("b2", "В чате все написали: «Я что-нибудь принесу». И принесли одно и то же.", "L"),
        ("b3", "А если приложение для праздника? Список: салаты, хлеб, напитки, ёлка. Взял — и галочка!", "O"),
        ("b4", "Деньги на стол — через Click. Кто не скинул — тому напоминание.", "L"),
        ("b5", "Отправь другу, который собирает всех на Новый год!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NGT = radial((8, 12, 30), (40, 70, 160), cy=0.45, r=1050).convert("RGBA")
G_RED = radial((24, 6, 12), (176, 34, 50), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone"); HAP = character("happy", "up")
FR = [("Тимур", ORG), ("Санжар", BLU), ("Бобур", GRN), ("Азиз", PINK)]
KIDS = {m: [kid(col, m, 170, h) for (n, col), h in zip(FR, [(60, 40, 30), (30, 24, 20), (90, 60, 36), (40, 30, 26)])] for m in ("smile", "sad")}


def bowl(s=220):
    im = Image.new("RGBA", (240, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([20, 20, 220, 100], fill=(246, 226, 150))
    for i, (x, y) in enumerate([(60, 50), (100, 40), (150, 52), (180, 64), (80, 72), (130, 70), (120, 52), (170, 44)]):
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(110, 190, 70) if i % 2 else (240, 140, 60))
    d.chord([10, 0, 230, 160], 0, 180, fill=WHITE); d.arc([10, 0, 230, 160], 0, 180, fill=(200, 200, 215), width=5)
    d.chord([40, 120, 200, 168], 0, 180, fill=(220, 220, 232))
    return im.resize((s, int(170 * s / 240)), Image.LANCZOS)


def bread_gap(t, s=220):
    im = Image.new("RGBA", (240, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 30, 230, 150], 40, outline=(255, 120, 120), width=8)
    center(d, 120, 90, "?", F("Black", 90), (255, 120, 120))
    return im.resize((s, int(170 * s / 240)), Image.LANCZOS)


def table(t, n=4, gap=True):
    im = Image.new("RGBA", (1000, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 150, 999, 359], 40, fill=(150, 90, 50)); d.rounded_rectangle([0, 150, 999, 200], 30, fill=(180, 112, 66))
    for i in range(n): im.alpha_composite(bowl(200), (20 + i * 200, 40 + (i % 2) * 20))
    if gap: im.alpha_composite(bread_gap(t, 170), (820, 60))
    return im


def s1(t, T):
    c = snow(G_NGT.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["4 оливье —", "а хлеба нет?!"], F("Black", 92), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 290, pop((t + .12) / .28))
    z = max(0, min(1, (1.2 - t) / .3))
    paste_c(c, table(t), W / 2, 1290, 1, min(1, t / .3))
    for i in range(4): paste_c(c, KIDS["sad"][i], 150 + i * 260, 1000 + math.sin(t * 6 + i) * 8, 0.9, min(1, max(0, (t - .5 - i * .12) / .2)))
    paste_c(c, SHK, W / 2 + 0 * z, 860 - 120 * (1 - z) + math.sin(t * 10) * 6, 0.34 + .40 * z, 1 if z > 0 else 0)
    return c


def s2(t, T):
    c = G_RED.copy(); k = t / T
    paste_c(c, pill(["«Я что-нибудь принесу»"], F("Black", 72), WHITE, (24, 24, 32, 255)), W / 2, 240, pop(t / .2))
    for i, (nm, col) in enumerate(FR):
        if k > i * .1: paste_c(c, msg(nm, "Я что-нибудь принесу)", col, w=860), W / 2 + (50 if i % 2 else -50), 440 + i * 165, 0.95, min(1, (k - i * .1) / .06))
    if k > .5:
        for i in range(4): paste_c(c, bowl(200), 170 + i * 245, 1200, pop((k - .5 - i * .06) / .08))
        paste_c(c, pill(["Оливье ×4"], F("Black", 64), INK, YEL + (255,)), 420, 1400, pop((k - .7) / .08))
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 900, 1400, 0.3)
    return c


ITEMS = [("Оливье", "Тимур"), ("Хлеб", "Азиз"), ("Напитки", "Санжар"), ("Мандарины", "Бобур"), ("Ёлка", "Я")]


def app(k):
    im, d = phone_frame("Новый год у Азиза", "31 декабря · 8 друзей", accent=RED)
    for i, (it, who) in enumerate(ITEMS):
        y = 230 + i * 150; ok = k > .15 + i * .14
        d.rounded_rectangle([40, y, 580, y + 126], 30, fill=(255, 255, 255), outline=(226, 226, 234), width=2)
        d.text((76, y + 18), it, font=F("Black", 44), fill=INK); d.text((76, y + 74), f"несёт: {who}" if ok else "свободно", font=F("SemiBold", 30), fill=GRN if ok else GREY)
        d.ellipse([480, y + 28, 550, y + 98], fill=GRN if ok else (232, 232, 238)); center(d, 515, y + 63, "✓" if ok else "", F("Black", 40), WHITE)
    return im


def s3(t, T):
    c = snow(G_NGT.copy(), t); k = t / T
    paste_c(c, pill(["Кто что несёт — видно"], F("Black", 72), WHITE, RED + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, app(k), 640, 1000, 0.84, min(1, t / .3)); paste_c(c, PH, 170, 1340, 0.3)
    return c


def pay(k):
    im = Image.new("RGBA", (900, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 559], 44, fill=(255, 255, 255, 250))
    d.text((40, 30), "На стол · по 50 000 сум", font=F("Bold", 40), fill=GREY)
    n = min(7, int(1 + k * 12)); d.text((40, 84), f"Скинули {n} из 8", font=F("Black", 76), fill=INK)
    for i in range(8):
        x, y = 40 + (i % 4) * 210, 220 + (i // 4) * 160; ok = i < n
        d.rounded_rectangle([x, y, x + 190, y + 130], 30, fill=(0, 170, 240) if ok else (232, 232, 238))
        center(d, x + 95, y + 65, "Click ✓" if ok else "—", F("Black", 38), WHITE if ok else GREY)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Деньги — через Click"], F("Black", 76), WHITE, GRN + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, pay(k), W / 2, 640, pop(t / .25))
    if k > .5: paste_c(c, notif("Санжар, скинь 50 000 на стол", "Новый год у Азиза · напоминание", "!", ORG, w=940), W / 2, 1050, pop((k - .5) / .06))
    if k > .5:
        for i in range(3): paste_c(c, KIDS["smile"][i], 230 + i * 310, 1380, 0.85, min(1, (k - .5) / .1))
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь другу,", "который собирает всех", "на Новый год"], t, WAVE, size=74); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/oliv_scenes", seed=659, frames=fr, tail=1.1)
