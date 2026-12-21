"""r1 21.12 (12:40): «1 января 100 человек купили абонемент — сколько будут ходить в феврале?!» — мини-квиз + идея приложения для зала, ~22 с.
100 точек-людей → варианты А/Б/В → ответ В: 12 из 100 (тают по неделям) → приложение: вход по QR, серия тренировок,
напоминание «Ты не был 3 дня» → CTA. Usage: reel_gym.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_barber import option
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("g1", "1 января 100 человек купили абонемент в зал. Сколько будут ходить в феврале?", "O"),
        ("g2", "А — 80? Б — 40? В — 12?", "L"),
        ("g3", "Правильно — В! Всего 12 из 100. Остальные бросили уже на второй неделе!", "O"),
        ("g4", "В приложении для зала — вход по QR, серия тренировок и напоминание: «Ты не был уже 3 дня!»", "L"),
        ("g5", "Отправь другу, который с 1 января точно начнёт ходить в зал!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_GYM = radial((10, 10, 20), (200, 60, 40), cy=0.45, r=1050).convert("RGBA")
G_QZ = radial((14, 8, 26), (110, 60, 200), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((24, 6, 10), (170, 30, 40), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
OPTS = [("А", "80 из 100", BLU), ("Б", "40 из 100", ORG), ("В", "12 из 100", PINK)]
KEEP = {3, 9, 17, 22, 38, 45, 51, 64, 70, 77, 86, 93}  # 12 «выживших»
DROP = {i: (0 if i in KEEP else 1 + (i * 37) % 3) for i in range(100)}  # неделя, когда бросил (1..3)


def dumbbell(s=1.0, col=(70, 70, 84)):
    im = Image.new("RGBA", (520, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 84, 410, 116], 14, fill=(190, 190, 200))
    for x in (40, 110, 360, 430):
        w = 70 if x in (40, 430) else 50; h = 170 if x in (110, 360) else 120
        x0 = x if x < 260 else x - w + 50
        d.rounded_rectangle([x0, 100 - h / 2, x0 + w, 100 + h / 2], 16, fill=col)
    return im.resize((int(520 * s), int(200 * s)), Image.LANCZOS)


def crowd(stage, sz=64, gap=16):
    """Сетка 10×10 людей; stage — сколько недель прошло (0..3, дробное)"""
    n = 10; side = n * sz + (n - 1) * gap; im = Image.new("RGBA", (side, side), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(100):
        x, y = (i % 10) * (sz + gap), (i // 10) * (sz + gap)
        w = DROP[i]; gone = 0 if w == 0 else max(0, min(1, stage - w + 1))
        col = tuple(int(a + (b - a) * gone) for a, b in zip((255, 236, 160) if w == 0 and stage >= 3 else (240, 240, 248), (70, 70, 84)))
        d.ellipse([x + sz * .3, y, x + sz * .7, y + sz * .4], fill=col)
        d.rounded_rectangle([x + sz * .18, y + sz * .44, x + sz * .82, y + sz], int(sz * .2), fill=col)
    return im


def s1(t, T):
    c = G_GYM.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["100 купили абонемент.", "Сколько дойдут до февраля?"], F("Black", 58), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 270, pop((t + .12) / .28))
    paste_c(c, pill(["1 января"], F("Black", 52), INK, WHITE + (255,)), W / 2, 450, pop((t - .3) / .2))
    paste_c(c, crowd(0), W / 2, 870, min(1, .2 + t / .8) * 0.9)
    paste_c(c, dumbbell(.7), 250, 1290 + math.sin(t * 6) * 8)
    z = max(0, min(1, (1.3 - t) / .3))  # первая секунда — герой крупно
    paste_c(c, SHK, W / 2 + 230 * (1 - z), 1380 - 250 * z + math.sin(t * 10) * 6, 0.40 + .34 * z)
    return c


def s2(t, T):
    c = G_QZ.copy(); k = t / T
    paste_c(c, pill(["Угадай: сколько", "будут ходить в феврале?"], F("Black", 70), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 230, pop(t / .25))
    for i, (L, s, col) in enumerate(OPTS):
        a = .12 + i * .25
        if k > a: paste_c(c, option(L, s, col), W / 2, 500 + i * 200, pop((k - a) / .06))
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, W / 2 - 160, 1290, 0.5)
    if k > .55: paste_c(c, pill(["Пиши ответ", "в комменты!"], F("Black", 52), INK, YEL + (255,)), 760, 1250, pop((k - .55) / .08))
    return c


def s3(t, T):
    k = t / T; c = (G_RED if k > .3 else G_QZ).copy()
    if k < .3:
        for i, (L, s, col) in enumerate(OPTS):
            paste_c(c, option(L, s, col, 1 if i == 2 else -1), W / 2, 500 + i * 200, 1.08 if i == 2 else .95)
        paste_c(c, PH, W / 2, 1350, 0.4)
    else:
        u = (k - .3) / .7; stage = min(3, u * 4)
        lab = ["1 января: 100", "Неделя 1: 70", "Неделя 2: 35", "Февраль: 12"][min(3, int(stage + .0001))]
        paste_c(c, pill([lab], F("Black", 76), WHITE, (24, 24, 32, 255)), W / 2, 300)
        paste_c(c, crowd(stage), W / 2, 800, 0.9)
        paste_c(c, SHK, W / 2, 1380 + math.sin(t * 9) * 8, 0.42)
    return c


def app(k):
    im, d = phone_frame("Зал · Юнусабад", "Мой абонемент", accent=ORG)
    # QR
    d.rounded_rectangle([150, 230, 470, 550], 30, fill=WHITE, outline=(230, 230, 236), width=3)
    for i in range(9):
        for j in range(9):
            if (i * 7 + j * 3 + i * j) % 3 == 0 or (i < 3 and j < 3) or (i > 5 and j < 3) or (i < 3 and j > 5):
                d.rectangle([180 + i * 29, 260 + j * 29, 180 + i * 29 + 26, 260 + j * 29 + 26], fill=INK)
    if k > .25: d.text((175, 570), "Вход ✓ 19:02", font=F("Black", 40), fill=GRN)
    # серия
    d.text((54, 650), "Серия тренировок", font=F("SemiBold", 30), fill=GREY)
    for i in range(7):
        on = i < (5 if k > .45 else 4); x = 54 + i * 74
        d.rounded_rectangle([x, 700, x + 62, 762], 18, fill=ORG if on else (236, 236, 242))
        center(d, x + 31, 731, "ПВСЧПСВ"[i], F("Bold", 28), WHITE if on else GREY)
    if k > .45: card(d, 40, 800, 540, 112, "Подряд", "5 дней — так держать!", col=ORG)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Вход по QR", "+ серия тренировок"], F("Black", 66), WHITE, ORG + (255,), colors=[WHITE, YEL]), W / 2, 210, pop(t / .2))
    paste_c(c, app(k), 600, 1000, 0.78, min(1, t / .3))
    if k > .62: paste_c(c, notif("Ты не был уже 3 дня!", "Зал · напоминание", "!", RED, w=900), W / 2, 470, pop((k - .62) / .06))
    Lp = LAP[("smug", talking(t))]; paste_c(c, Lp, 180, 1450, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь другу, который", "с 1 января точно", "начнёт ходить в зал"], t, WAVE, size=72); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/gym_scenes", seed=701, frames=fr, tail=1.1)
