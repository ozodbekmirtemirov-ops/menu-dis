"""r2 23.12 (20:10): «Корпоратив: скинулись 20 — а пришли 35?!» — групповая новогодняя ситуация + идея приложения, ~15 с, с зацикливанием
(последний кадр = тот же зал, что и первый). Зал: 20 стульев, 35 гостей → плов на 20 / стульев 20 / в зале 35 → приложение: список
оплативших, отметка на входе 20/20 → «Отправь в чат офиса, где это случилось». Usage: reel_korporativ.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("k1", "Корпоратив: скинулись 20 — а пришли 35?!", "O"),
        ("k2", "Плов на 20. Стульев 20. А в зале — 35.", "L"),
        ("k3", "В приложении — список: кто оплатил, тот и в зале. 20 из 20.", "L"),
        ("k4", "Отправь в чат офиса, где это случилось!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_HALL = radial((22, 8, 18), (190, 40, 90), cy=0.45, r=1050).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave")
COLS = [BLU, ORG, PINK, GRN, (150, 90, 230), (90, 190, 200), (200, 120, 80), (120, 120, 140)]
rnd = [(math.sin(i * 12.9898) * 43758.5453) % 1 for i in range(80)]


def garland(t):
    im = Image.new("RGBA", (W, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(x, 30 + 40 * math.sin(x / W * math.pi * 3)) for x in range(0, W + 1, 20)]
    d.line(pts, fill=(60, 120, 60), width=6)
    for i, (x, y) in enumerate(pts[::3]):
        col = [RED, YEL, BLU, GRN][(i + int(t * 4)) % 4]; d.ellipse([x - 12, y - 4, x + 12, y + 20], fill=col)
    return im


def hall(t, n_people, k_show=1.0):
    """Стол + 20 стульев; гости: первые 20 за столом, лишние стоят сзади"""
    im = Image.new("RGBA", (1040, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(min(n_people, 35)):
        if i < 20:
            x, y = 40 + (i % 10) * 98, 120 + (i // 10) * 330
        else:
            j = i - 20; x, y = 20 + (j % 8) * 128 + (j // 8) * 60, 620 + (j // 8) * 120
        k = kid(COLS[i % 8], "sad" if i >= 20 else "smile", s=110 if i < 20 else 120)
        im.alpha_composite(k, (int(x), int(y + math.sin(t * 5 + i) * 3)))
    for r in range(2):
        y = 230 + r * 330; d.rounded_rectangle([20, y, 1020, y + 70], 18, fill=(240, 240, 245))
        for i in range(10): d.ellipse([60 + i * 98, y + 12, 108 + i * 98, y + 56], fill=(255, 190, 80))  # плов
    return im


def s1(t, T):
    c = G_HALL.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    c.alpha_composite(garland(t), (0, 90))
    paste_c(c, pill(["Скинулись 20 —", "а пришли 35?!"], F("Black", 74), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 330, 1.0)
    n = int(20 + min(1, t / (T * .8)) * 15)
    paste_c(c, hall(t, n), W / 2, 1040, 0.95)
    paste_c(c, pill([f"{n} / 20"], F("Black", 70), WHITE, RED + (255,) if n > 20 else (24, 24, 32, 255)), 860, 560)
    paste_c(c, pill(["Корпоратив"], F("Black", 48), INK, WHITE + (255,)), 230, 560)
    z = max(0, min(1, (1.3 - t) / .3))
    paste_c(c, SHK, W / 2 + 300 * (1 - z), 1520 - 200 * z + math.sin(t * 10) * 6, 0.34 + .32 * z)
    return c


def s2(t, T):
    c = G_HALL.copy(); k = t / T
    c.alpha_composite(garland(t), (0, 90))
    items = [("Плов", "на 20", WHITE), ("Стульев", "20", WHITE), ("В зале", "35", RED)]
    for i, (a, b, col) in enumerate(items):
        if k > i * .25:
            bg = RED + (255,) if col == RED else WHITE + (250,)
            fg = WHITE if col == RED else INK
            paste_c(c, pill([f"{a}: {b}"], F("Black", 70), fg, bg), W / 2, 330 + i * 150, pop((k - i * .25) / .08))
    paste_c(c, hall(t, 35), W / 2, 1220, 0.8)
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 900, 1600, 0.3)
    return c


LIST = ["Азиз", "Нигора", "Бекзод", "Лола", "Сардор", "Дильшод", "Мадина"]


def app(k):
    im, d = phone_frame("Корпоратив 27.12", "оплатили через Click", accent=PINK)
    n = int(k * 9) + 1
    for i, nm in enumerate(LIST[:n]):
        y = 220 + i * 92; d.rounded_rectangle([40, y, 580, y + 80], 24, fill=(244, 244, 248))
        d.ellipse([56, y + 14, 108, y + 66], fill=GRN); center(d, 82, y + 40, "✓", F("Black", 30), WHITE)
        d.text((128, y + 18), nm, font=F("Bold", 36), fill=INK); d.text((420, y + 20), "в списке", font=F("SemiBold", 28), fill=GRN)
    if k > .6: card(d, 40, 880, 540, 112, "В зале", "20 из 20 ✓", col=GRN)
    return im


def s3(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Оплатил —", "значит в списке"], F("Black", 70), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 230, pop(t / .2))
    paste_c(c, app(k), 600, 1020, 0.8, min(1, t / .25))
    Lp = LAP[("smug", talking(t))]; paste_c(c, Lp, 180, 1450, 0.3)
    return c


def s4(t, T):
    """CTA поверх того же зала, что и в 1-м кадре -> зацикливание"""
    c = G_HALL.copy(); c.alpha_composite(garland(t), (0, 90))
    k = t / T
    paste_c(c, hall(t, 35), W / 2, 1040, 0.95, max(0.35, k))
    paste_c(c, pill(["Отправь в чат офиса,", "где это случилось!"], F("Black", 66), WHITE, (0, 0, 0, 200), colors=[WHITE, YEL]), W / 2, 330, pop(t / .25))
    if t > .35: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), WHITE, PUR + (255,)), W / 2, 560, pop((t - .35) / .25))
    paste_c(c, WAVE, W / 2, 1450, 0.36)
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4], OUT, os.path.dirname(os.path.abspath(OUT)) + "/korp_scenes", seed=743, frames=fr, tail=0.5)
