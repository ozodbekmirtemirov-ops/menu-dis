"""r2 21.12 (20:10): «Понедельник, 9:00 — в офисе 20 человек, а на месте 6?!» — POV-ситуация + идея приложения для офиса, ~22 с.
Пустые столы → чат «уже еду / пробка / на встрече» → начальник полчаса обзванивает всех → приложение: отметка по геолокации,
кто пришёл / опаздывает / в отпуске → CTA «Отправь коллеге, который всегда „уже едет“». Usage: reel_office.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("o1", "Понедельник, 9:00. В офисе 20 человек — а на месте 6?!", "O"),
        ("o2", "В чате: «Уже еду», «Пробка на Чиланзаре», «Я на встрече». А где они на самом деле?", "L"),
        ("o3", "А начальник полчаса обзванивает каждого. И так каждое утро!", "O"),
        ("o4", "В приложении для офиса — отметка по геолокации. Кто пришёл, кто опаздывает, кто в отпуске — видно сразу.", "L"),
        ("o5", "Отправь коллеге, который всегда «уже едет»!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_OFF = radial((8, 12, 22), (40, 110, 200), cy=0.45, r=1050).convert("RGBA")
G_CHT = radial((14, 8, 26), (110, 60, 200), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((24, 6, 10), (170, 30, 40), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone"); SAD = character("sad", "phone")
HERE = {1, 4, 6, 11, 13, 18}
COLS = [BLU, ORG, PINK, GRN, (150, 90, 230), (90, 190, 200)]


def clock(hh, mm, s=260):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2
    d.ellipse([4, 4, s - 4, s - 4], fill=WHITE, outline=INK, width=10)
    for i in range(12):
        a = i * math.pi / 6; d.line([c + math.sin(a) * c * .78, c - math.cos(a) * c * .78, c + math.sin(a) * c * .88, c - math.cos(a) * c * .88], fill=INK, width=6)
    am = mm / 60 * 2 * math.pi; ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi
    d.line([c, c, c + math.sin(ah) * c * .45, c - math.cos(ah) * c * .45], fill=INK, width=12)
    d.line([c, c, c + math.sin(am) * c * .7, c - math.cos(am) * c * .7], fill=RED, width=7); d.ellipse([c - 12, c - 12, c + 12, c + 12], fill=INK)
    return im


def desks(t):
    """Офис 5×4: 20 столов, заняты 6"""
    im = Image.new("RGBA", (960, 820), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(20):
        x, y = (i % 5) * 192, (i // 5) * 205
        d.rounded_rectangle([x + 10, y + 110, x + 182, y + 190], 18, fill=(150, 110, 80))
        d.rounded_rectangle([x + 60, y + 70, x + 132, y + 118], 8, fill=(40, 40, 50)); d.rectangle([x + 90, y + 118, x + 102, y + 130], fill=(40, 40, 50))
        if i in HERE:
            k = kid(COLS[i % 6], "smile", s=110); im.alpha_composite(k, (int(x + 41), int(y - 20 + math.sin(t * 5 + i) * 3)))
        else:
            d.ellipse([x + 70, y + 20, x + 122, y + 66], outline=(255, 130, 130), width=5)
            center(d, x + 96, y + 43, "?", F("Black", 36), (255, 130, 130))
    return im


def s1(t, T):
    c = G_OFF.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["9:00 — в офисе 20 человек,", "а на месте 6?!"], F("Black", 58), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 250, pop((t + .12) / .28))
    paste_c(c, pill(["Понедельник"], F("Black", 50), INK, WHITE + (255,)), 300, 430, pop((t - .3) / .2))
    paste_c(c, clock(9, 0, 200), 820, 440, pop((t - .2) / .2))
    paste_c(c, desks(t), W / 2, 960, min(1, .3 + t / .6) * .95)
    paste_c(c, pill(["6 / 20"], F("Black", 70), WHITE, RED + (255,)), W / 2, 1420, pop((t - 1.2) / .2))
    z = max(0, min(1, (1.3 - t) / .3))  # первая секунда — герой крупно
    paste_c(c, SHK, W / 2 + 300 * (1 - z), 1500 - 250 * z + math.sin(t * 10) * 6, 0.36 + .38 * z)
    return c


CHAT = [("Азиз", "Уже еду! 🚕"[:-2], BLU), ("Дильшод", "Пробка на Чиланзаре", ORG), ("Нигора", "Я на встрече", PINK), ("Бекзод", "5 минут!", GRN)]


def s2(t, T):
    c = G_CHT.copy(); k = t / T
    paste_c(c, pill(["Чат «Офис»", "9:07"], F("Black", 66), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 220, pop(t / .25))
    for i, (n, s, col) in enumerate(CHAT):
        a = .06 + i * .14
        if k > a: paste_c(c, msg(n, s, col), W / 2, 450 + i * 170, pop((k - a) / .05))
    if k > .68:
        paste_c(c, pill(["А где они", "на самом деле?"], F("Black", 64), INK, YEL + (255,)), 720, 1270, pop((k - .68) / .06))
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 250, 1320, 0.45)
    return c


def callphone(n, s=1.0):
    im, d = phone_frame("Звонки", "сегодня утром", accent=RED)
    names = ["Азиз", "Дильшод", "Нигора", "Бекзод", "Сардор", "Лола", "Жасур"]
    for i in range(min(n, 7)):
        y = 230 + i * 118; d.rounded_rectangle([40, y, 580, y + 100], 28, fill=(255, 236, 236))
        d.text((66, y + 26), names[i], font=F("Bold", 42), fill=INK); d.text((420, y + 26), "✗ нет", font=F("Black", 40), fill=RED)
    return im


def s3(t, T):
    c = G_RED.copy(); k = t / T; mm = int(min(30, k * 34))
    paste_c(c, pill(["Начальник звонит", "каждому…"], F("Black", 70), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 220, pop(t / .25))
    paste_c(c, callphone(int(1 + k * 8)), 640, 1000, 0.72)
    paste_c(c, clock(9, mm, 220), 220, 620)
    paste_c(c, pill([f"9:{mm:02d}"], F("Black", 64), WHITE, (24, 24, 32, 255)), 220, 800)
    paste_c(c, SAD, 230, 1330 + math.sin(t * 6) * 6, 0.4)
    if k > .55: paste_c(c, pill(["−30 минут", "каждое утро"], F("Black", 46), INK, YEL + (255,)), 225, 1010, pop((k - .55) / .08))
    return c


STAT = [("Азиз", "Пришёл 8:52", GRN, "✓"), ("Дильшод", "Опаздывает · 12 мин", ORG, "!"), ("Нигора", "Встреча · Юнусабад", BLU, "•"),
        ("Бекзод", "Пришёл 8:58", GRN, "✓"), ("Лола", "В отпуске до 28.12", GREY, "–")]


def app(k):
    im, d = phone_frame("Офис · сегодня", "отметка по геолокации", accent=BLU)
    n = int(k * 7) + 1
    for i, (nm, st, col, g) in enumerate(STAT[:n]):
        y = 230 + i * 118; d.rounded_rectangle([40, y, 580, y + 100], 28, fill=(244, 244, 248))
        d.ellipse([58, y + 22, 114, y + 78], fill=col); center(d, 86, y + 50, g, F("Black", 34), WHITE)
        d.text((134, y + 12), nm, font=F("Bold", 36), fill=INK); d.text((134, y + 56), st, font=F("SemiBold", 28), fill=col if col != GREY else (120, 120, 130))
    if k > .8: card(d, 40, 850, 540, 112, "На месте", "18 из 20 ✓", col=GRN)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Отметка", "по геолокации"], F("Black", 74), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 210, pop(t / .2))
    paste_c(c, app(k), 600, 1010, 0.8, min(1, t / .3))
    Lp = LAP[("smug", talking(t))]; paste_c(c, Lp, 180, 1450, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь коллеге,", "который всегда", "«уже едет»"], t, WAVE, size=80); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/off_scenes", seed=709, frames=fr, tail=1.1)
