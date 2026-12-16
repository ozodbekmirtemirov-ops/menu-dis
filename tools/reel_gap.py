"""r2 16.12 (20:10, главный): «Мамин гап: скинулись 10 подруг — а чья очередь забирать деньги?!» — идея приложения для гапа, ~22 с.
10 подруг вокруг 10 млн → спор в чате → очередь на все месяцы + Click-галочки → напоминание, декабрь — Нодира → CTA.
Usage: reel_gap.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("g1", "Мамин гап. Скинулись 10 подруг. А чья очередь забирать деньги?!", "O"),
        ("g2", "Дилноза говорит: моя! Нодира: нет, моя! А Шахноза вообще ещё не сдала.", "L"),
        ("g3", "А если приложение? Очередь — на все месяцы вперёд. Сдала через Click — и все видят галочку!", "O"),
        ("g4", "Кто забыл — напомним. Декабрь — Нодира. И никаких споров!", "L"),
        ("g5", "Отправь той, кто собирает деньги в вашем гапе!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
DARK = rk.DARK
G_PNK = radial((18, 8, 14), (160, 44, 104), cy=0.45, r=1000).convert("RGBA")
G_ORG = radial((16, 10, 6), (160, 90, 20), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
SH = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
VIO = (150, 110, 255)
COLS = [PINK, VIO, ORG, BLU, GRN]; HAIR = [(40, 26, 22), (84, 50, 30), (26, 20, 20), (110, 66, 36), (58, 34, 28)]
NAMES = ["Дилноза", "Нодира", "Шахноза", "Мама", "Гулноза", "Малика", "Зарина", "Севара", "Лола", "Камола"]


def lady(col, hair, mood="smile", s=200):
    """Подруга: длинные волосы, серьги, платье"""
    im = Image.new("RGBA", (200, 270), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sk = (242, 202, 170)
    d.rounded_rectangle([18, 12, 182, 214], 78, fill=hair)
    d.rounded_rectangle([40, 176, 160, 268], 40, fill=col); d.rectangle([40, 226, 160, 270], fill=col); d.rounded_rectangle([84, 150, 116, 194], 14, fill=sk)
    d.ellipse([38, 36, 162, 172], fill=sk); d.pieslice([34, 18, 166, 124], 180, 360, fill=hair); d.polygon([(34, 70), (110, 66), (38, 108)], fill=hair)
    for x in (72, 128): d.ellipse([x - 8, 96, x + 8, 116], fill=(50, 34, 28)); d.line([x - 14, 92, x + 12, 88 if x > 100 else 94], fill=(50, 34, 28), width=4)
    for x in (56, 144): d.ellipse([x - 11, 118, x + 11, 134], fill=(245, 160, 150))
    for x in (38, 162): d.ellipse([x - 6, 124, x + 6, 138], fill=(255, 205, 80))
    if mood == "smile": d.arc([78, 108, 122, 148], 15, 165, fill=(196, 50, 70), width=7)
    elif mood == "wow": d.ellipse([88, 128, 112, 156], fill=(170, 50, 60))
    else: d.arc([80, 130, 120, 160], 195, 345, fill=(196, 50, 70), width=7)
    return im.resize((s, int(270 * s / 200)), Image.LANCZOS)


LAD = {m: [lady(COLS[i % 5], HAIR[(i * 2 + i // 5) % 5], m) for i in range(10)] for m in ("smile", "wow", "sad")}


def money(w=300):
    im = Image.new("RGBA", (340, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(6):
        y = 170 - i * 24; x = 10 + (i % 2) * 14
        d.rounded_rectangle([x, y, x + 300, y + 52], 10, fill=(74, 168, 104), outline=(38, 110, 64), width=4); d.rectangle([x + 124, y, x + 176, y + 52], fill=(250, 240, 210))
    return im.resize((w, int(230 * w / 340)), Image.LANCZOS)


def ring(c, t, mood, cx=W / 2, cy=930, n=10, rx=400, ry=330, sc=.72):
    pos = []
    for i in range(10):
        a = -math.pi / 2 + i * math.tau / 10; pos.append((cy + ry * math.sin(a), cx + rx * math.cos(a), i))
    for y, x, i in sorted(pos):
        a = .05 + i * .06
        if t > a: paste_c(c, LAD[mood][i], x, y + math.sin(t * 8 + i) * 7, sc * pop((t - a) / .15))


def app(k, paid):
    im, d = phone_frame("Гап · 10 подруг", "По 1 000 000 сум в месяц", accent=PINK)
    d.text((44, 222), "Чья очередь", font=F("Black", 40), fill=INK)
    for i, (m, nm) in enumerate([("Декабрь", "Нодира"), ("Январь", "Дилноза"), ("Февраль", "Мама"), ("Март", "Лола")]):
        if k <= .02 + i * .07: break
        y = 280 + i * 86; on = i == 0
        d.rounded_rectangle([40, y, 580, y + 74], 22, fill=PINK if on else WHITE, outline=(230, 230, 236), width=3)
        d.text((62, y + 20), m, font=F("SemiBold", 30), fill=WHITE if on else GREY)
        f = F("Black", 34); tw, _, _ = text_size(d, nm, f); d.text((556 - tw, y + 16), nm, font=f, fill=WHITE if on else INK)
    d.text((44, 640), f"Сдали {paid} из 10", font=F("Black", 40), fill=INK)
    d.rounded_rectangle([40, 698, 580, 728], 15, fill=(225, 225, 232)); d.rounded_rectangle([40, 698, 40 + 54 * paid, 728], 15, fill=GRN)
    for i, nm in enumerate(["Дилноза", "Нодира", "Мама", "Шахноза"]):
        y = 748 + i * 92; ok = paid >= [2, 4, 7, 10][i]
        d.rounded_rectangle([40, y, 580, y + 80], 22, fill=WHITE, outline=GRN if ok else (230, 230, 236), width=4)
        d.text((62, y + 20), nm, font=F("Bold", 34), fill=INK); s = "Click ✓" if ok else "ждём…"
        f = F("Bold", 28); tw, th, oy = text_size(d, s, f); d.rounded_rectangle([534 - tw, y + 15, 562, y + 65], 16, fill=GRN if ok else ORG); d.text((548 - tw, y + 40 - th / 2 - oy), s, font=f, fill=WHITE)
    return im


def s1(t, T):
    c = G_PNK.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Мамин гап: 10 млн —", "чья очередь забирать?!"], F("Black", 74), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 260, pop((t + .12) / .28))
    ring(c, t + .5, "wow")
    paste_c(c, money(330), W / 2, 930 + math.sin(t * 6) * 8)
    paste_c(c, pill(["10 000 000 сум"], F("Black", 48), INK, YEL + (255,)), W / 2, 1060)
    paste_c(c, SH, 900, 1440, 0.26)
    return c


def s2(t, T):
    c = G_ORG.copy(); k = t / T
    paste_c(c, pill(["Чат «Гап» · спор"], F("Black", 72), WHITE, RED + (255,)), W / 2, 210, pop(t / .25))
    if k > .02: paste_c(c, LAD["wow"][0], 170, 520, 1.15 * pop((k - .02) / .05)); paste_c(c, msg("Дилноза", "Моя очередь!", PINK, 720), 680, 500, pop((k - .02) / .05))
    if k > .32: paste_c(c, LAD["wow"][1], 910, 830, 1.15 * pop((k - .32) / .05)); paste_c(c, msg("Нодира", "Нет, моя!!!", VIO, 720), 400, 810, pop((k - .32) / .05))
    if k > .58: paste_c(c, LAD["sad"][2], 170, 1140, 1.15 * pop((k - .58) / .05)); paste_c(c, msg("Шахноза", "Ой… я ещё не сдала", ORG, 720), 680, 1120, pop((k - .58) / .05))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 860, 1420, 0.3)
    return c


def s3(t, T):
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Очередь — на все", "месяцы вперёд"], F("Black", 72), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 240, pop(t / .25))
    paste_c(c, app((k - .24) * 1.2, int(9 * max(0, min(1, (k - .62) / .28)))), 630, 1000, 0.84, min(1, t / .3))
    paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    if k < .3:
        paste_c(c, pill(["Забыла? Напомним"], F("Black", 76), WHITE, ORG + (255,)), W / 2, 230, pop(t / .25))
        paste_c(c, app(1, 9 if k < .22 else 10), W / 2, 900, 0.92)
        if k > .05: paste_c(c, notif("Шахноза, сдайте 1 млн сум", "Гап · сегодня последний день", "!", PINK), W / 2, 1330, pop((k - .05) / .05))
    else:
        u = t - T * .3
        paste_c(c, pill(["Декабрь: Нодира ✓"], F("Black", 84), WHITE, GRN + (255,)), W / 2, 250, pop(u / .25))
        ring(c, 9 + t, "smile")
        paste_c(c, LAD["smile"][1], W / 2, 850 - abs(math.sin(u * 6)) * 26, 1.25); paste_c(c, money(300), W / 2, 1060)
        if k > .55: paste_c(c, pill(["10 000 000 сум · 0 споров"], F("Black", 56), INK, YEL + (255,)), W / 2, 1450, pop((k - .55) / .06))
    return c


def s5(t, T):
    c = DARK.copy(); cta(c, ["Отправь той,", "кто собирает деньги", "в вашем гапе"], t, WAVE, size=76); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/gp_scenes", seed=601, frames=fr, tail=1.1)
