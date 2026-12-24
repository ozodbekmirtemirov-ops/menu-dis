"""r2 24.12 (20:10): «Ёлка в садике: детей 25 — а подарков 19?!» — групповая новогодняя ситуация (родительский чат) + идея приложения
для группы садика, ~15 с, с зацикливанием (последний кадр = та же ёлка, что и первый). Ёлка, 25 детей, 19 подарков → конверт с наличными,
кто сдал — не помнит никто → приложение: оплатил через Click — подарок с именем, 25/25 → «Отправь в чат садика, где это случилось».
Usage: reel_sadik.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("g1", "Ёлка в садике: детей 25 — а подарков 19?!", "O"),
        ("g2", "Сдавали наличными в конверт. Кто сдал — никто не помнит.", "L"),
        ("g3", "В приложении группы: оплатил через Click — подарок с именем. 25 из 25.", "L"),
        ("g4", "Отправь в чат садика, где это случилось!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NY = radial((8, 10, 30), (40, 80, 190), cy=0.45, r=1050).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave")
COLS = [BLU, ORG, PINK, GRN, (150, 90, 230), (90, 190, 200), (200, 120, 80), (240, 200, 60)]
GIFT = [RED, BLU, GRN, ORG, PINK, (150, 90, 230)]


def snow(t, n=50):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(n):
        x = (i * 211 + math.sin(t + i) * 30) % W; y = (i * 137 + t * (60 + i % 5 * 20)) % H; r = 3 + i % 4
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 150))
    return im


def tree(t, s=1.0):
    im = Image.new("RGBA", (520, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([235, 540, 285, 620], fill=(110, 70, 40))
    for i, (y0, w) in enumerate([(60, 140), (200, 200), (340, 250)]):
        d.polygon([(260, y0), (260 - w, y0 + 200), (260 + w, y0 + 200)], fill=(30, 140 - i * 10, 70))
    d.regular_polygon((260, 50, 40), 5, rotation=-18, fill=(255, 215, 0))
    for i in range(14):
        x = 260 + math.sin(i * 2.3) * (60 + i * 12); y = 160 + i * 28
        col = [RED, YEL, BLU, PINK][(i + int(t * 4)) % 4]; d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=col)
    return im.resize((int(520 * s), int(640 * s)), Image.LANCZOS) if s != 1 else im


def gift(col, s=90, name=None):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, s * .3, s - 4, s - 2], 10, fill=col); d.rectangle([s * .44, s * .3, s * .56, s - 2], fill=YEL)
    d.rounded_rectangle([0, s * .2, s, s * .36], 6, fill=col); d.ellipse([s * .28, 0, s * .5, s * .24], outline=YEL, width=6); d.ellipse([s * .5, 0, s * .72, s * .24], outline=YEL, width=6)
    if name: center(d, s / 2, s * .66, name, F("Bold", int(s * .2)), WHITE)
    return im


def scene(t, n_gifts):
    """Ёлка + подарки под ней + 25 детей (у кого нет подарка — грустные)"""
    im = Image.new("RGBA", (1040, 1000), (0, 0, 0, 0))
    paste_c(im, tree(t), 520, 300, 0.85)
    for i in range(n_gifts):
        x = 150 + (i % 10) * 82; y = 560 + (i // 10) * 70
        paste_c(im, gift(GIFT[i % 6], 80), x, y)
    for i in range(25):
        x = 20 + (i % 9) * 106 + (i // 9 % 2) * 50; y = 720 + (i // 9) * 95
        k = kid(COLS[i % 8], "sad" if i >= n_gifts else "smile", s=100)
        im.alpha_composite(k, (int(x), int(y + math.sin(t * 5 + i) * 3)))
    return im


def s1(t, T):
    c = G_NY.copy(); c.alpha_composite(snow(t)); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Детей 25 —", "а подарков 19?!"], F("Black", 86), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 300, pop((t + .12) / .28))
    n = int(25 - min(1, t / (T * .8)) * 6)
    paste_c(c, scene(t, n), W / 2, 1060, 0.95)
    paste_c(c, pill([f"{n} / 25"], F("Black", 64), WHITE, RED + (255,) if n < 25 else (24, 24, 32, 255)), 840, 540)
    paste_c(c, pill(["Ёлка в садике"], F("Black", 48), INK, WHITE + (255,)), 260, 540)
    z = max(0, min(1, (1.3 - t) / .3))
    paste_c(c, SHK, W / 2 + 300 * (1 - z), 1480 - 160 * z + math.sin(t * 10) * 6, 0.3 + .3 * z)
    return c


def envelope():
    im = Image.new("RGBA", (720, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 200, 700, 600], 24, fill=(235, 215, 170)); d.polygon([(20, 200), (360, 420), (700, 200)], fill=(220, 195, 145))
    d.rounded_rectangle([90, 0, 630, 330], 10, fill=(250, 250, 245))
    d.text((120, 24), "Сдали на подарки:", font=F("Black", 38), fill=INK)
    rows = [("Азиз", "✓?"), ("Лола", "?"), ("Тимур", "✓"), ("Мадина", "??")]
    for i, (a, b) in enumerate(rows):
        d.text((130, 86 + i * 58), a, font=F("Bold", 36), fill=(60, 60, 70)); d.text((470, 86 + i * 58), b, font=F("Black", 36), fill=RED)
    center(d, 360, 500, "НАЛИЧНЫЕ", F("Black", 52), (140, 100, 50))
    return im.rotate(-3, expand=True, resample=Image.BICUBIC)


def s2(t, T):
    c = G_NY.copy(); k = t / T
    paste_c(c, pill(["Кто сдал? Никто", "не помнит"], F("Black", 76), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 280, pop(t / .25))
    paste_c(c, envelope(), W / 2, 850, 0.95, min(1, t / .3))
    paste_c(c, LAP[("wide", talking(t) and t < T - .3)], 820, 1380, 0.32)
    return c


LIST = ["Азиз", "Лола", "Тимур", "Мадина", "Сардор", "Нилуфар", "Бобур"]


def app(k):
    im, d = phone_frame("Ёлка 27.12", "группа «Солнышко» · Click", accent=PINK)
    n = int(k * 8) + 1
    for i, nm in enumerate(LIST[:n]):
        y = 220 + i * 92; d.rounded_rectangle([40, y, 580, y + 80], 24, fill=(244, 244, 248))
        d.ellipse([56, y + 14, 108, y + 66], fill=GRN); center(d, 82, y + 40, "✓", F("Black", 30), WHITE)
        d.text((128, y + 18), nm, font=F("Bold", 36), fill=INK)
        im.alpha_composite(gift(GIFT[i % 6], 60), (500, y + 10))
    if k > .6: card(d, 40, 880, 540, 112, "Подарков", "25 из 25 ✓", col=GRN)
    return im


def s3(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Оплатил —", "подарок с именем"], F("Black", 70), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 230, pop(t / .2))
    paste_c(c, app(k), 600, 1020, 0.8, min(1, t / .25))
    paste_c(c, LAP[("smug", talking(t))], 180, 1450, 0.3)
    return c


def s4(t, T):
    """CTA поверх той же ёлки, что в 1-м кадре -> зацикливание"""
    c = G_NY.copy(); c.alpha_composite(snow(t)); k = t / T
    paste_c(c, scene(t, 19), W / 2, 1060, 0.95, max(0.35, k))
    paste_c(c, pill(["Отправь в чат садика,", "где это случилось!"], F("Black", 66), WHITE, (0, 0, 0, 200), colors=[WHITE, YEL]), W / 2, 300, pop(t / .25))
    if t > .35: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), WHITE, PUR + (255,)), W / 2, 520, pop((t - .35) / .25))
    paste_c(c, WAVE, W / 2, 1460, 0.34)
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4], OUT, os.path.dirname(os.path.abspath(OUT)) + "/sad_scenes", seed=757, frames=fr, tail=0.5)
