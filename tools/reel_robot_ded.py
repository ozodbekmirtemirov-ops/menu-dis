"""r1 30.12 (12:40): «Ташкент, 2050. Робот Дед Мороз перепутал все подарки». Мир «Ташкент 2050» + поворот, без шаблона двух цифр.
Мне — вязаные носки, бабушке — игровой шлем → ноутбук: робот развозит по списку, написанному от руки в 2026-м → «кто пишет от руки?!» →
«ты, в 13 лет, тетрадка „Подарки“; а бабушка третий час гуляет в шлеме по Самарканду» → списки только в My Week.
Голоса: Dmitry (a1, a2, a4, a6; atempo 1.3), ноутбук cartesia Alexei (a3, a5; atempo 1.25).
Usage: reel_robot_ded.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_taxi2050 as tx
from reel_granny_call import granny

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("a1", "Ташкент, 2050 год. Робот Дед Мороз перепутал все подарки!", "O"),
        ("a2", "Мне — вязаные носки. А бабушке — игровой шлем?!", "O"),
        ("a3", "Он развозит по списку. А список написан от руки. В 2026-м.", "L"),
        ("a4", "Кто вообще пишет списки от руки?!", "O"),
        ("a5", "Ты. Тебе было 13. Тетрадка «Подарки». А бабушка уже третий час гуляет по Самарканду. В шлеме.", "L"),
        ("a6", "Всё. Списки — только в My Week. Отправь другу, который пишет списки на бумажке.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NIGHT, G_RED, G_TEAL, G_GRN = tx.G_NIGHT, tx.G_RED, tx.G_TEAL, tx.G_GRN
G_WARM = radial((24, 14, 8), (200, 120, 50), cy=0.45, r=1100).convert("RGBA")
SHK = character("shock", "up"); HAP = character("happy", "up"); WAVE = character("happy", "wave"); SAD = character("sad", "down")
title = tx.title


def robot(t, s=1.0, talk=False):
    """Робот Дед Мороз 2050: металлический корпус, красная шапка, борода-голограмма, глаза-диоды, мешок, реактивные ботинки."""
    im = Image.new("RGBA", (420, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = int(40 + 20 * math.sin(t * 30))
    for x in (150, 270): d.polygon([(x - 26, 560), (x + 26, 560), (x, 560 + f)], fill=(255, 160, 40))
    d.ellipse([280, 250, 410, 400], fill=(150, 90, 50)); d.ellipse([320, 236, 370, 266], fill=(120, 70, 40))
    d.rounded_rectangle([90, 250, 330, 520], 50, fill=(196, 40, 52)); d.rectangle([90, 490, 330, 520], fill=WHITE)
    d.rounded_rectangle([140, 300, 280, 420], 20, fill=(40, 44, 60))
    for i in range(3): d.ellipse([160 + i * 40, 340, 184 + i * 40, 364], fill=(0, 230, 255) if int(t * 4 + i) % 3 else (255, 220, 80))
    d.rounded_rectangle([120, 520, 180, 565], 14, fill=(170, 176, 190)); d.rounded_rectangle([240, 520, 300, 565], 14, fill=(170, 176, 190))
    d.rounded_rectangle([110, 90, 310, 260], 46, fill=(186, 192, 206)); d.rounded_rectangle([130, 120, 290, 230], 34, fill=(30, 34, 50))
    for x in (175, 245): d.ellipse([x - 18, 148, x + 18, 184], fill=(0, 230, 255))
    d.polygon([(130, 200), (290, 200), (250, 300), (210, 320), (170, 300)], fill=(240, 248, 255, 220))
    d.rounded_rectangle([180, 206 if not talk else 200, 240, 222 if not talk else 236], 8, fill=(60, 70, 100))
    d.polygon([(120, 100), (220, 10), (300, 100)], fill=(210, 36, 46)); d.ellipse([205, -4, 235, 26], fill=WHITE)
    d.rounded_rectangle([104, 86, 316, 120], 16, fill=WHITE)
    d.line([310, 140, 360, 100], fill=(170, 176, 190), width=8); d.ellipse([350, 88, 374, 112], fill=RED if int(t * 3) % 2 else YEL)
    return im.resize((int(420 * s), int(620 * s)), Image.LANCZOS) if s != 1 else im


def socks(s=1.0):
    im = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, (dx, col) in enumerate([(0, (220, 60, 70)), (110, (60, 140, 220))]):
        d.rounded_rectangle([40 + dx, 20, 120 + dx, 200], 30, fill=col)
        d.rounded_rectangle([40 + dx, 150, 175 + dx, 230], 40, fill=col)
        for y in (50, 90, 130): d.line([48 + dx, y, 112 + dx, y], fill=WHITE, width=8)
    return im.resize((int(300 * s), int(300 * s))) if s != 1 else im


def helmet(s=1.0):
    im = Image.new("RGBA", (360, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 40, 350, 200], 60, fill=(30, 30, 40)); d.rounded_rectangle([36, 66, 324, 174], 44, fill=(110, 60, 255))
    d.rounded_rectangle([60, 86, 300, 120], 16, fill=(170, 140, 255)); d.arc([0, 0, 360, 120], 190, 350, fill=(60, 60, 70), width=16)
    return im.resize((int(360 * s), int(220 * s))) if s != 1 else im


def granny_vr(mood="happy", s=1.0):
    g = granny(mood, 1.0, phone=False)
    h = helmet(.82); g.alpha_composite(h, (260 - h.width // 2, 165))
    return g.resize((int(520 * s), int(760 * s)), Image.LANCZOS) if s != 1 else g


def paper(t, kids=False):
    """Список на бумаге в клетку, «от руки»."""
    im = Image.new("RGBA", (640, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 639, 759], 24, fill=(252, 250, 240))
    for y in range(60, 760, 40): d.line([0, y, 640, y], fill=(200, 220, 240), width=2)
    d.line([70, 0, 70, 760], fill=(240, 150, 150), width=3)
    pen = (40, 60, 150)
    d.text((100, 40), "Подарки" if kids else "Список · 2026", font=F("Black", 54), fill=pen)
    rows = ["мне — носки (тёплые!)", "бабушке — шлем,", "  гулять по Самарканду", "папе — ...", "маме — ..."] if kids else \
           ["1. носки", "2. шлем", "3. ......", "4. клякса"]
    for i, r in enumerate(rows):
        if t > .2 + i * .25: d.text((100, 150 + i * 92), r, font=F("SemiBold", 44), fill=pen)
    if kids: d.text((380, 650), "Озод, 13 лет", font=F("Bold", 36), fill=(200, 60, 60))
    else: d.ellipse([430, 470, 540, 560], fill=(40, 60, 150, 200))
    return im


def dome(s=1.0):
    """Регистан-мотив: бирюзовый купол и портал (Самарканд)."""
    im = Image.new("RGBA", (520, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([60, 180, 460, 420], fill=(214, 170, 110)); d.rounded_rectangle([190, 220, 330, 420], 70, fill=(40, 120, 160))
    d.ellipse([150, 40, 370, 260], fill=(40, 170, 190)); d.rectangle([150, 150, 370, 200], fill=(214, 170, 110))
    for x in (40, 460): d.rectangle([x - 20, 60, x + 20, 420], fill=(200, 150, 90)); d.ellipse([x - 26, 40, x + 26, 80], fill=(40, 170, 190))
    for x in range(80, 460, 40): d.rectangle([x, 200, x + 20, 214], fill=(40, 140, 170))
    return im.resize((int(520 * s), int(420 * s))) if s != 1 else im


def s1(t, T):  # крючок
    c = G_NIGHT.copy(); tx.city(c, t)
    title(c, ["ТАШКЕНТ · 2050", "ПОДАРКИ ПЕРЕПУТАНЫ"], t, RED, 290, 72)
    paste_c(c, robot(t, .95, talk=False), 330 + 30 * math.sin(t * 2), 980 + 16 * math.sin(t * 5))
    paste_c(c, SHK, 820, 1200, .45)
    return c


def s2(t, T):  # носки и шлем
    c = G_RED.copy(); title(c, ["МНЕ — НОСКИ.", "БАБУШКЕ — ШЛЕМ?!"], t, (130, 20, 40), 290, 82)
    paste_c(c, SAD, 290, 1100, .5); paste_c(c, socks(.9), 300, 1430, pop((t - .1) / .25))
    if t > T * .4: paste_c(c, granny("wait", .62, phone=False), 790, 1060, pop((t - T * .4) / .25)); paste_c(c, helmet(.7), 790, 1460, pop((t - T * .45) / .25))
    return c


def s3(t, T):  # список от руки
    c = G_TEAL.copy(); title(c, ["Список написан", "ОТ РУКИ"], t, ORG, 290, 88)
    paste_c(c, paper(t), 420, 1000, .82)
    paste_c(c, robot(t, .5), 880, 840)
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], 860, 1380, .38)
    return c


def s4(t, T):  # кто пишет от руки?!
    c = G_RED.copy(); title(c, ["КТО ВООБЩЕ", "ПИШЕТ ОТ РУКИ?!"], t, (130, 20, 40), 300, 88)
    paste_c(c, SHK, W / 2, 1100 + math.sin(t * 30) * (6 if t < .6 else 0), .66)
    return c


def s5(t, T):  # разгадка: ты, в 13; бабушка в Самарканде
    if t < T * .5:
        c = G_WARM.copy(); title(c, ["ТЫ.", "В 13 ЛЕТ"], t, PUR, 290, 96)
        paste_c(c, paper(t, kids=True), 420, 1000, .82)
        paste_c(c, LAP[("smug", talking(t))], 860, 1380, .38)
        return c
    u = t - T * .5
    c = G_TEAL.copy(); paste_c(c, dome(1.2), W / 2, 780)
    paste_c(c, pill(["А бабушка — в Самарканде!"], F("Black", 62), WHITE, GRN + (255,)), W / 2, 300, pop(u / .3))
    paste_c(c, granny_vr("happy", .85), W / 2 + 20 * math.sin(u * 3), 1250)
    paste_c(c, pill(["3-й час в шлеме"], F("Bold", 46), INK, YEL + (255,)), 840, 1000, pop((u - .4) / .25))
    return c


def week_phone(t):
    im, d = phone_frame("My Week · Подарки", "список, который не потеряется", 620, 1000)
    rows = [("Бабушке", "VR-шлем ✓ (ей нравится!)", GRN), ("Мне", "носки → наушники", BLU), ("Папе", "термос", ORG), ("Маме", "цветы · 31 дек", PINK)]
    for i, (a, b, col) in enumerate(rows):
        if t > i * .4: card(d, 34, 230 + i * 165, 552, 140, a, b, col)
    return im


def s6(t, T):
    c = G_GRN.copy(); title(c, ["Списки —", "ТОЛЬКО В MY WEEK"], t, (30, 110, 70), 290, 84)
    paste_c(c, week_phone(t), 380, 960, .8)
    paste_c(c, WAVE, 860, 1180, .38)
    if t > T * .45:
        paste_c(c, pill(["Отправь другу, который", "пишет списки на бумажке"], F("Bold", 44), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 1440, pop((t - T * .45) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/robot_scenes", seed=893, frames=fr, tail=1.0)
