"""r1 27.12 (12:40): «Три часа ночи. И тут… ёлка заговорила» — мир «вещи ожили» (без шаблона двух цифр).
Голая ёлка стоит с 1 декабря → ругается на Озода → «завтра нарядим» → «ты говоришь „завтра“ 26 дней, игрушки плачут на балконе»
(коробка с плачущими шарами) → My Week: сегодня 19:00 — наряжаем всей семьёй, напоминание всем → ёлка сияет: «Вот теперь — Новый год!».
Голоса: Dmitry (Озод, atempo 1.2), ёлка — cartesia Alexei (atempo 1.1). voice_dir: e1..e6.wav.
Usage: reel_yolka_talks.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
SUBS = [("e1", "Три часа ночи. И тут… ёлка заговорила.", "O"),
        ("e2", "Хозяин! Я стою тут с 1 декабря. Голая! Где мои игрушки?!", "L"),
        ("e3", "Завтра нарядим, честно!", "O"),
        ("e4", "Ты говоришь «завтра» уже 26 дней. А игрушки плачут в коробке на балконе!", "L"),
        ("e5", "Ладно! My Week: сегодня в 19:00 — наряжаем всей семьёй. Напоминание всем!", "O"),
        ("e6", "Ух ты… Вот теперь — Новый год!", "L")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NIGHT = radial((4, 6, 18), (30, 40, 110), cy=0.45, r=1100).convert("RGBA")
G_RED = radial((24, 6, 10), (170, 30, 50), cy=0.45, r=1050).convert("RGBA")
G_BAL = radial((6, 10, 20), (60, 80, 120), cy=0.45, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
G_GOLD = radial((24, 16, 4), (220, 150, 30), cy=0.42, r=1100).convert("RGBA")
SLP = character("sleepy", "down"); SHK = character("shock", "up"); NEU = character("neutral", "down")
HAP = character("happy", "phone"); WAVE = character("happy", "wave")
TG = (30, 130, 70)


def ytree(t, mood="angry", dressed=False, talk=False, s=1.0):
    """Говорящая ёлка: лицо на нижнем ярусе; mood angry/sad/happy/sleepy; dressed — шары, гирлянда, звезда"""
    im = Image.new("RGBA", (700, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([320, 770, 380, 860], fill=(110, 70, 40)); d.rounded_rectangle([250, 840, 450, 890], 18, fill=(150, 40, 50))
    for i, (y0, w) in enumerate([(90, 170), (270, 240), (460, 320)]):
        d.polygon([(350, y0), (350 - w, y0 + 260), (350 + w, y0 + 260)], fill=(TG[0], TG[1] - i * 12, TG[2]))
    if dressed:
        d.regular_polygon((350, 80, 56), 5, rotation=-18, fill=(255, 215, 0))
        for k in range(3):
            pts = [(350 - (120 + k * 90) + j * 12, 300 + k * 190 + math.sin(j * .5) * 26) for j in range(int((240 + k * 180) / 12))]
            d.line(pts, fill=(255, 236, 160), width=6)
            for j, (x, y) in enumerate(pts[::3]):
                on = (j + int(t * 6)) % 3 == 0
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=[RED, YEL, BLU, PINK][j % 4] if on else (90, 90, 90))
        for i in range(10):
            x = 350 + math.sin(i * 2.1) * (70 + i * 22); y = 230 + i * 50
            d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=[RED, BLU, ORG, PINK, (150, 90, 230)][i % 5])
            d.ellipse([x - 12, y - 14, x - 2, y - 4], fill=(255, 255, 255, 160))
    # лицо
    ey = 600
    for x in (290, 410):
        d.ellipse([x - 34, ey - 34, x + 34, ey + 34], fill=WHITE)
        if mood == "sleepy": d.rectangle([x - 36, ey - 36, x + 36, ey + 2], fill=(TG[0], TG[1] - 24, TG[2]))
        d.ellipse([x - 14, ey - 10, x + 14, ey + 18], fill=INK)
    if mood == "angry":
        d.line([250, 548, 320, 572], fill=INK, width=12); d.line([450, 548, 380, 572], fill=INK, width=12)
    if mood == "sad":
        d.line([250, 568, 320, 548], fill=INK, width=10); d.line([450, 568, 380, 548], fill=INK, width=10)
    mo = 20 if talk else 4
    if mood == "happy": d.chord([300, 650, 400, 720 + mo], 0, 180, fill=(120, 20, 30))
    else: d.ellipse([320, 670, 380, 680 + mo * 2], fill=(120, 20, 30))
    return im.resize((int(700 * s), int(900 * s)), Image.LANCZOS) if s != 1 else im


def ball_toy(col, s=120, cry=False, t=0):
    im = Image.new("RGBA", (s, s + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([s * .4, 0, s * .6, s * .16], fill=(200, 180, 90)); d.ellipse([4, s * .14, s - 4, s + 6], fill=col)
    for x in (s * .35, s * .65):
        d.arc([x - 12, s * .5, x + 12, s * .62], 200, 340, fill=INK, width=5)
        if cry:
            ty = s * .62 + (t * 120 + x) % 40
            d.ellipse([x - 6, ty, x + 6, ty + 16], fill=(110, 180, 255))
    d.arc([s * .38, s * .74, s * .62, s * .9], 200, 340, fill=INK, width=5)
    return im


def box(t):
    im = Image.new("RGBA", (640, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, col in enumerate([RED, BLU, ORG, PINK]):
        im.alpha_composite(ball_toy(col, 120, True, t + i), (70 + i * 125, 40 + int(math.sin(t * 5 + i) * 8)))
    d.rectangle([30, 200, 610, 500], fill=(170, 120, 70)); d.rectangle([30, 200, 610, 240], fill=(140, 95, 55))
    center(d, 320, 370, "ИГРУШКИ НГ", F("Black", 56), (90, 55, 30))
    return im


def title(c, lines, t, bg=RED, y=320, size=88):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def clock(c, s="03:00"):
    paste_c(c, pill([s], F("Black", 64), (120, 255, 160), (0, 0, 0, 200), pad=(30, 14)), 170, 140)


def s1(t, T):  # крючок
    c = G_NIGHT.copy(); clock(c); title(c, ["ЁЛКА", "ЗАГОВОРИЛА"], t, RED, 330, 104)
    awake = t > T * .45
    paste_c(c, ytree(t, "angry" if awake else "sleepy", talk=awake and talking(t)), 330, 1150, .78)
    paste_c(c, SHK if awake else SLP, 820 + (math.sin(t * 50) * 10 if awake and t < T * .7 else 0), 1170, .5)
    return c


def s2(t, T):  # ёлка ругается
    c = G_RED.copy(); title(c, ["С 1 декабря —", "ГОЛАЯ!"], t, (120, 20, 30), 320, 86)
    sh = math.sin(t * 30) * 6
    paste_c(c, ytree(t, "angry", talk=talking(t) and t < T - .3), W / 2 + sh, 1100, 1.0)
    return c


def s3(t, T):  # завтра!
    c = G_NIGHT.copy(); clock(c, "03:01")
    paste_c(c, pill(["«Завтра нарядим,", "честно!»"], F("Black", 80), INK, YEL + (255,)), W / 2, 330, pop(t / .25))
    paste_c(c, NEU, 700, 1150, .62); paste_c(c, ytree(t, "angry"), 240, 1200, .5)
    return c


def s4(t, T):  # 26 дней + плачущие игрушки
    c = G_BAL.copy(); title(c, ["«Завтра» —", "уже 26 дней"], t, (120, 20, 30), 320, 86)
    paste_c(c, box(t), W / 2, 960, 1.15)
    paste_c(c, pill(["балкон"], F("Bold", 44), WHITE, (0, 0, 0, 150)), W / 2, 640)
    paste_c(c, ytree(t, "sad", talk=talking(t)), 880, 1420, .36)
    return c


def mw_phone(t):
    im, d = phone_frame("My Week", "Сегодня, 27 декабря", 600, 1000)
    card(d, 40, 230, 520, 130, "19:00 · вся семья", "Наряжаем ёлку!", GRN)
    for i, who in enumerate(["Мама", "Папа", "Сестра"]):
        if t > .8 + i * .5: card(d, 40, 390 + i * 150, 520, 130, "Напоминание ✓", who + ": придёт в 19:00", BLU)
    return im


def s5(t, T):  # My Week
    c = G_GRN.copy(); title(c, ["План на сегодня"], t, (30, 110, 70), 280, 80)
    paste_c(c, mw_phone(t), 360, 980, .9); paste_c(c, HAP, 850, 1120, .45)
    return c


def s6(t, T):  # финал: ёлка сияет
    c = G_GOLD.copy(); c.alpha_composite(snow(t) if 'snow' in globals() else Image.new("RGBA", (W, H)))
    title(c, ["Вот теперь —", "Новый год!"], t, RED, 300, 88)
    paste_c(c, ytree(t, "happy", dressed=True, talk=talking(t) and t < 1.6), 380, 1060, .9)
    paste_c(c, WAVE, 860, 1150, .42)
    if t > T * .45: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 40), WHITE, PUR + (255,)), W / 2, 1480, pop((t - T * .45) / .3))
    return c


def snow(t, n=50):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(n):
        x = (i * 211 + math.sin(t + i) * 30) % W; y = (i * 137 + t * (60 + i % 5 * 20)) % H; r = 3 + i % 4
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 150))
    return im


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/yolka_scenes", seed=811, frames=fr, tail=1.2)
