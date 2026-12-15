"""r1 15.12 (12:40): «Мама звонит в садик — уже 5-й раз за утро?!» — родители + владельцы частных садиков, идея приложения для садика, ~22 с.
5 звонков → у воспитателя 25 детей и 1 телефон → приложение: пришёл/позавтракал/гуляет → фото, посещения, Click →
«Отправь другу, у которого частный садик». Usage: reel_kindergarten.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("k1", "Мама звонит в садик — уже пятый раз за утро?!", "O"),
        ("k2", "Поел? Поспал? Не плачет? А у воспитателя 25 детей и один телефон.", "L"),
        ("k3", "А если приложение? Мама открыла — и видит: пришёл, позавтракал, гуляет.", "O"),
        ("k4", "Фото за день, посещения, оплата через Click. И телефон больше не звонит.", "L"),
        ("k5", "Отправь другу, у которого частный садик!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_ORG = radial((16, 10, 6), (160, 90, 20), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
COLS = [BLU, GRN, ORG, PINK, (150, 110, 255)]
KIDS = [kid(c, m, hair=h) for c, m, h in zip(COLS, ["smile", "cry", "smile", "cry", "smile"], [(60, 40, 30), (30, 24, 22), (96, 62, 40), (40, 28, 24), (70, 46, 30)])]
HAPPYK = [kid(c, "smile", hair=h) for c, h in zip(COLS, [(60, 40, 30), (30, 24, 22), (96, 62, 40), (40, 28, 24), (70, 46, 30)])]


def call(n, tm, w=860):
    im = Image.new("RGBA", (w, 116), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 115], 34, fill=WHITE); d.ellipse([22, 18, 102, 98], fill=RED)
    center(d, 62, 58, str(n), F("Black", 46), WHITE)
    d.text((128, 14), "Мама Амира", font=F("Bold", 38), fill=INK); d.text((128, 64), "Входящий звонок", font=F("SemiBold", 30), fill=GREY)
    f = F("Black", 40); tw, th, oy = text_size(d, tm, f); d.text((w - 34 - tw, 58 - th / 2 - oy), tm, font=f, fill=RED)
    return im


STEPS = [("08:15", "Пришёл в садик", GRN), ("08:50", "Позавтракал: каша ✓", ORG), ("10:30", "Гуляет во дворе", BLU), ("13:00", "Тихий час", (150, 110, 255))]


def app(n=4, full=False):
    im, d = phone_frame("Мой садик", "Амир · группа «Солнышко»", accent=ORG)
    for i, (tm, s, col) in enumerate(STEPS[:3 if full else 4]):
        if i >= n: break
        y = 230 + i * 128
        d.rounded_rectangle([40, y, 580, y + 110], 26, fill=WHITE, outline=(230, 230, 236), width=3)
        d.rounded_rectangle([58, y + 24, 70, y + 86], 6, fill=col)
        d.text((90, y + 14), tm, font=F("SemiBold", 28), fill=GREY); d.text((90, y + 50), s, font=F("Bold", 38), fill=INK)
    if full:
        d.rounded_rectangle([40, 624, 580, 860], 28, fill=(206, 232, 255)); d.rectangle([40, 790, 580, 832], fill=(140, 205, 130)); d.rounded_rectangle([40, 800, 580, 860], 28, fill=(140, 205, 130))
        for i in range(3): k = HAPPYK[i].resize((118, 159)); im.alpha_composite(k, (90 + i * 160, 690))
        d.rounded_rectangle([56, 638, 250, 684], 16, fill=WHITE); d.text((74, 644), "Фото дня", font=F("Bold", 30), fill=INK)
        card(d, 40, 880, 540, 112, "Посещения за декабрь", "10 из 11 дней", col=GRN)
        card(d, 40, 1006, 540, 112, "Оплата за месяц", "Click ✓", col=BLU, vcol=GRN)
    return im


def s1(t, T):
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Мама звонит в садик —", "5-й раз за утро?!"], F("Black", 72), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 250, pop(t / .28))
    for i, tm in enumerate(["08:20", "08:45", "09:10", "09:40", "10:05"]):
        a = .1 + i * .28
        if t > a: paste_c(c, call(i + 1, tm), W / 2 + (math.sin(t * 45) * 6 if i == 4 else 0), 440 + i * 128, 1, min(1, (t - a) / .12))
    paste_c(c, SH, W / 2, 1290 + math.sin(t * 10) * 6, 0.5)
    return c


def s2(t, T):
    c = G_ORG.copy(); k = t / T
    paste_c(c, pill(["25 детей — 1 телефон"], F("Black", 74), WHITE, RED + (255,)), W / 2, 210, pop(t / .25))
    for i, (s, x) in enumerate([("Поел?", 180), ("Поспал?", 480), ("Не плачет?", 840)]):
        a = .03 + i * .12
        if k > a: paste_c(c, pill([s], F("Black", 50), INK, WHITE + (255,)), x, 400, pop((k - a) / .06))
    for r in range(3):
        for i in range(5):
            idx = r * 5 + i
            if k > .1 + idx * .025: paste_c(c, KIDS[(i + r * 2) % 5], 150 + i * 195, 620 + r * 215 + math.sin(t * 9 + idx) * 8, 0.8)
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1390, 0.34)
    return c


def s3(t, T):
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Мама открыла —", "и всё видит"], F("Black", 72), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 240, pop(t / .25))
    paste_c(c, app(0 if k < .35 else 1 + int((k - .35) / .17)), 620, 1020, 0.82, min(1, t / .3))
    paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["0 звонков ✓"], F("Black", 84), WHITE, GRN + (255,)), W / 2, 200, pop(t / .25))
    paste_c(c, app(4, True), 610, 960, 0.94, min(1, t / .25))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 170, 1400, 0.26)
    return c


def s5(t, T):
    c = DARK.copy(); cta(c, ["Отправь другу,", "у которого", "частный садик"], t, WAVE, size=84); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/kg_scenes", seed=577, frames=fr, tail=1.5)
