"""r2 15.12 (20:10, главный): «„Буду“ написали 10 — а пришли 7?!» — футбол с друзьями (21:00), идея приложения для сбора команды, ~23 с.
7 из 10 → чат 100 сообщений, отговорки → приложение: «Иду» + доля за поле через Click → запасной занимает место, 10/10 →
«Отправь другу, который всегда пишет „буду“». Usage: reel_football7.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("f1", "Футбол в 9 вечера. «Буду» написали десять. А пришли семь?!", "O"),
        ("f2", "В чате 100 сообщений. Один заболел, второй спит, третий уже час «в пути».", "L"),
        ("f3", "А если приложение? Нажал «Иду» — и сразу оплатил свою долю за поле. Всё честно!", "O"),
        ("f4", "Кто-то не может? Место сразу получает запасной. Десять из десяти!", "L"),
        ("f5", "Отправь другу, который всегда пишет «буду» — и не приходит!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
DARK = rk.DARK; G_BLU = radial((6, 10, 18), (30, 80, 150), cy=0.42, r=1000).convert("RGBA")
SH = character("shock", "up"); HAP = character("happy", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")


def pitch():
    c = vgrad((20, 96, 52), (10, 56, 32)).convert("RGBA"); d = ImageDraw.Draw(c)
    for i in range(0, 8, 2): d.rectangle([0, i * 240, W, i * 240 + 240], fill=(24, 108, 58))
    ln = (190, 230, 200)
    d.rectangle([40, 120, W - 40, H - 60], outline=ln, width=8); d.line([40, 1090, W - 40, 1090], fill=ln, width=8)
    d.ellipse([W / 2 - 190, 900, W / 2 + 190, 1280], outline=ln, width=8)
    return c
PITCH = pitch()
NAMES = ["Азиз", "Бобур", "Тимур", "Жасур", "Санжар", "Камрон", "Дима", "Отабек", "Рустам", "Шерзод"]


def squad(c, n, y0, t=9, gap=.1, scale=1.15):
    for i in range(10):
        a = .15 + i * gap
        if t > a: paste_c(c, jersey(i + 1, BLU if i < n else None, label=None if i < n else "?"), 160 + (i % 5) * 190, y0 + (i // 5) * 190, scale, pop((t - a) / .15))


def app(n, pay=1.0, sub=False):
    im, d = phone_frame("Футбол · Вт 21:00", "Поле на Чиланзаре", accent=GRN)
    d.text((40, 226), f"Идут {n} из 10", font=F("Black", 46), fill=INK)
    d.rounded_rectangle([40, 296, 580, 332], 18, fill=(225, 225, 232)); d.rounded_rectangle([40, 296, 40 + 54 * n, 332], 18, fill=GRN)
    rows = ["Озодбек", "Азиз", "Бобур", "Тимур", "Отабек"]
    for i, nm in enumerate(rows):
        y = 360 + i * 100; st = ("Click ✓", GRN) if (i < 4 and n >= 3 + i * 2) else ("ждём…", ORG)
        if i == 4 and sub: nm, st = "Шерзод (запасной)", ("Иду ✓", GRN)
        elif i == 4: st = ("не может", RED) if n >= 9 else ("ждём…", ORG)
        d.rounded_rectangle([40, y, 580, y + 86], 24, fill=WHITE, outline=GRN if (i == 4 and sub) else (230, 230, 236), width=4)
        d.text((62, y + 24), nm, font=F("Bold", 34), fill=INK)
        f = F("Bold", 28); tw, th, oy = text_size(d, st[0], f)
        d.rounded_rectangle([562 - tw - 28, y + 18, 562, y + 68], 16, fill=st[1]); d.text((548 - tw, y + 43 - th / 2 - oy), st[0], font=f, fill=WHITE)
    card(d, 40, 872, 540, 112, "Твоя доля за поле", "30 000 сум", col=BLU)
    d.rounded_rectangle([40, 1006, 580, 1112], 34, fill=GRN if pay > .5 else (200, 205, 212)); center(d, 310, 1059, "Иду ✓" if pay > .5 else "Иду", F("Black", 50), WHITE)
    return im


def s1(t, T):
    c = PITCH.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["«Буду» написали 10 —", "а пришли 7?!"], F("Black", 76), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 290, pop(t / .28))
    squad(c, 7, 560, t, .12)
    paste_c(c, SH, W / 2, 1220 + math.sin(t * 10) * 6, 0.58)
    paste_c(c, ball(80, t * 4), 880, 1400 - abs(math.sin(t * 5)) * 120)
    return c


def s2(t, T):
    c = G_BLU.copy(); k = t / T
    paste_c(c, pill(["Чат «Футбол» · 100 сообщений"], F("Black", 54), WHITE, (0, 0, 0, 0)), W / 2, 200, pop(t / .25))
    ms = [("Отабек", "Я заболел, пацаны", PINK, .28), ("Рустам", "zzz… (был в сети 14:02)", ORG, .48), ("Шерзод", "Уже в пути!!!", GRN, .66), ("Шерзод", "Почти подъехал (час спустя)", GRN, .82)]
    paste_c(c, msg("Озодбек", "Кто сегодня будет?", BLU), W / 2, 370, 1, min(1, t / .2))
    for i, (n, s, col, a) in enumerate(ms):
        if k > a: paste_c(c, msg(n, s, col), W / 2, 535 + i * 165, 1, min(1, (k - a) / .05))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1340, 0.42)
    return c


def s3(t, T):
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Нажал «Иду» —", "оплатил свою долю"], F("Black", 70), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 240, pop(t / .25))
    paste_c(c, app(3 + int(6 * max(0, min(1, (k - .3) / .6))), 1 if k > .38 else 0), 620, 1010, 0.82, min(1, t / .3))
    paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):
    c = PITCH.copy(); k = t / T; full = k > .55
    if not full:
        paste_c(c, pill(["Не может? → запасной"], F("Black", 70), WHITE, ORG + (255,)), W / 2, 230, pop(t / .25))
        paste_c(c, app(10 if k > .32 else 9, 1, k > .32), W / 2, 930, 0.95)
        if k > .22: paste_c(c, notif("Место свободно — идёшь?", "Футбол · Вт 21:00 · запасной", "!", GRN), W / 2, 1330, 1, pop((k - .22) / .08))
    else:
        u = t - T * .55
        paste_c(c, pill(["10 из 10 ✓"], F("Black", 110), WHITE, GRN + (255,)), W / 2, 310, pop(u / .25))
        squad(c, 10, 580, u + .2, .04)
        paste_c(c, HAP, W / 2, 1230 - abs(math.sin(u * 7)) * 30, 0.58); paste_c(c, ball(80, u * 6), 880, 1400 - abs(math.sin(u * 6)) * 160)
    return c


def s5(t, T):
    c = DARK.copy(); cta(c, ["Отправь другу,", "который всегда «буду» —", "и не приходит"], t, WAVE, size=64); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/fb_scenes", seed=587, frames=fr, tail=1.1)
