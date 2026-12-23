"""r1 23.12 (12:40): «Запись к врачу на 15:00 — а принял в 16:30?!» — POV-ситуация + идея приложения для клиники, ~21 с.
Часы 15:00→16:30 → коридор: 8 человек, у всех «на 15:00» → отпросился на час, ждал полтора → приложение: живая очередь
«Перед вами 2, ваше время 15:40», уведомление «Пора выходить» → CTA. Usage: reel_doctor.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_office import clock
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("d1", "Запись к врачу на 15:00 — а принял в 16:30?!", "O"),
        ("d2", "В коридоре ещё 8 человек. И у всех тоже — «на 15:00».", "L"),
        ("d3", "Полтора часа в очереди! А с работы отпросился на час!", "O"),
        ("d4", "В приложении для клиники — живая очередь. «Перед вами 2, ваше время 15:40». И напоминание: пора выходить.", "L"),
        ("d5", "Отправь другу, который полдня сидит в очереди к врачу!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_HOS = radial((8, 16, 22), (30, 140, 150), cy=0.45, r=1050).convert("RGBA")
G_COR = radial((10, 10, 24), (70, 80, 190), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((24, 6, 10), (170, 30, 40), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); SAD = character("sad", "phone")
COLS = [BLU, ORG, PINK, GRN, (150, 90, 230), (90, 190, 200), (200, 120, 80), (120, 120, 140)]


def door(s=1.0):
    im = Image.new("RGBA", (300, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 299, 519], 20, fill=(230, 236, 240)); d.rounded_rectangle([30, 90, 270, 500], 12, fill=(200, 210, 218))
    d.rounded_rectangle([40, 14, 260, 76], 14, fill=(30, 140, 150)); center(d, 150, 45, "ВРАЧ", F("Black", 40), WHITE)
    d.ellipse([228, 290, 252, 314], fill=(120, 120, 130))
    return im


def bench(n, t):
    """Скамья с n пациентами"""
    im = Image.new("RGBA", (1000, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 230, 999, 280], 16, fill=(150, 110, 80)); d.rectangle([40, 280, 60, 330], fill=(110, 80, 60)); d.rectangle([940, 280, 960, 330], fill=(110, 80, 60))
    for i in range(n):
        k = kid(COLS[i % 8], "smile" if i % 3 else "sad", s=120); im.alpha_composite(k, (int(10 + i * 122), int(110 + math.sin(t * 4 + i) * 3)))
    return im


def s1(t, T):
    c = G_HOS.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Запись на 15:00 —", "а принял в 16:30?!"], F("Black", 62), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 250, pop((t + .12) / .28))
    k = min(1, t / T); mins = int(90 * k)
    hh, mm = 15 + mins // 60, mins % 60
    paste_c(c, clock(hh, mm, 300), 300, 700, pop((t - .1) / .2))
    paste_c(c, pill([f"{hh}:{mm:02d}"], F("Black", 72), WHITE, (24, 24, 32, 255)), 300, 920, pop((t - .2) / .2))
    paste_c(c, door(), 790, 760, 0.95)
    z = max(0, min(1, (1.3 - t) / .3))  # первая секунда — герой крупно
    paste_c(c, SHK, W / 2 + 280 * (1 - z), 1500 - 230 * z + math.sin(t * 10) * 6, 0.38 + .36 * z)
    return c


def s2(t, T):
    c = G_COR.copy(); k = t / T
    paste_c(c, pill(["Коридор", "15:05"], F("Black", 66), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 220, pop(t / .25))
    paste_c(c, bench(8, t), W / 2, 640, min(1, .3 + t / .5) * 1.0)
    paste_c(c, pill(["8 человек"], F("Black", 64), WHITE, RED + (255,)), W / 2, 900, pop((k - .15) / .1))
    for i in range(3):
        a = .35 + i * .15
        if k > a: paste_c(c, pill(["«Я на 15:00!»"], F("Bold", 44), INK, WHITE + (250,)), [260, 560, 830][i], 1080 + (i % 2) * 110, pop((k - a) / .06))
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 250, 1400, 0.4)
    return c


def s3(t, T):
    c = G_RED.copy(); k = t / T
    paste_c(c, pill(["1,5 часа", "в очереди"], F("Black", 84), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 260, pop(t / .25))
    paste_c(c, notif("Ты где? Совещание в 16:00!", "Начальник · 15:58", "!", RED), W / 2, 560, pop((k - .25) / .1))
    paste_c(c, pill(["Отпросился", "на 1 час"], F("Black", 52), INK, YEL + (255,)), 760, 900, pop((k - .45) / .1))
    paste_c(c, SAD, 320, 1180 + math.sin(t * 6) * 6, 0.5)
    return c


QUEUE = [("Дилноза", "у врача", GRN, "▶"), ("Азиз", "15:20", BLU, "1"), ("Лола", "15:30", BLU, "2"), ("Вы", "15:40", ORG, "★")]


def app(k):
    im, d = phone_frame("Клиника · очередь", "кардиолог · каб. 12", accent=(30, 140, 150))
    n = int(k * 6) + 1
    for i, (nm, st, col, g) in enumerate(QUEUE[:n]):
        y = 230 + i * 118; d.rounded_rectangle([40, y, 580, y + 100], 28, fill=(255, 242, 222) if nm == "Вы" else (244, 244, 248))
        d.ellipse([58, y + 22, 114, y + 78], fill=col); center(d, 86, y + 50, g, F("Black", 32), WHITE)
        d.text((134, y + 26), nm, font=F("Bold", 40), fill=INK); d.text((430, y + 26), st, font=F("Black", 40), fill=col)
    if k > .35: card(d, 40, 740, 540, 112, "Перед вами", "2 человека", col=BLU)
    if k > .55: card(d, 40, 870, 540, 112, "Ваше время", "15:40 ✓", col=GRN)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Живая очередь"], F("Black", 76), WHITE, (30, 140, 150, 255)), W / 2, 200, pop(t / .2))
    paste_c(c, app(k), 600, 1000, 0.8, min(1, t / .3))
    if k > .72: paste_c(c, notif("Пора выходить! Вы — через 20 мин", "Клиника · 15:15", "!", GRN, w=940), W / 2, 380, pop((k - .72) / .08))
    Lp = LAP[("smug", talking(t))]; paste_c(c, Lp, 180, 1450, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь другу,", "который полдня", "сидит у врача"], t, WAVE, size=80); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/doc_scenes", seed=739, frames=fr, tail=1.0)
