"""r2 01.01.2027 (20:10): «Папа: „Кто потратил все деньги в декабре?!“ И вся семья смотрит на меня». Семейный юмор + тёплый поворот
+ витрина My Capital, без двух цифр в крючке. Подозреваемые: брат — такси, сестра — подарки, я — мандарины → ноутбук открывает My Capital:
самая большая трата декабря — ювелирный, покупатель папа → папа: «Тихо! Это был сюрприз!» → мама: «Кольцо?! Мне?! Прощаю декабрь!» →
«Отправь в семейный чат, где вечно ищут, куда ушли деньги».
Голоса: Dmitry (m1, m2, m5, m7; atempo 1.3), ноутбук cartesia Alexei (m3, m4; 1.25), мама inworld Svetlana (m6; 1.1). voice_dir: m1..m7.wav.
Usage: reel_papa_money.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_mandarin as rm
import reel_uborka as ru
import reel_pult as rp

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("m1", "Папа кричит: «Кто потратил все деньги в декабре?!» И все смотрят на меня.", "O"),
        ("m2", "Брат — на такси. Сестра — на подарки. Я — только мандарины!", "O"),
        ("m3", "Открываю My Capital. Самая большая трата декабря…", "L"),
        ("m4", "…ювелирный магазин. Покупатель — папа.", "L"),
        ("m5", "Папа покраснел: «Тихо! Это был сюрприз!»", "O"),
        ("m6", "Мама: «Кольцо?! Мне?! Ну всё, прощаю декабрь!»", "O"),
        ("m7", "Отправь в семейный чат, где вечно ищут, куда ушли деньги.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_NOIR = radial((10, 10, 16), (80, 60, 120), cy=0.45, r=1000).convert("RGBA")
G_CAP = radial((6, 20, 12), (40, 170, 90), cy=0.42, r=1100).convert("RGBA")
G_GOLD = radial((24, 18, 6), (200, 150, 30), cy=0.42, r=1100).convert("RGBA")
G_PINK = radial((26, 8, 20), (210, 70, 140), cy=0.42, r=1100).convert("RGBA")
SHK = character("shock", "up"); SAD = character("sad", "down"); HAP = character("happy", "wave"); PHN = character("happy", "phone")
DAD_HAIR = (40, 30, 24)


def title(c, lines, t, bg=RED, y=300, size=82):
    sh = math.sin(t * 40) * 8 if t < .6 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def papa(mood="angry", s=1.0):
    """Папа: голова крупно (на основе rm.face('dad')) + плечи в рубашке"""
    im = Image.new("RGBA", (520, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 400, 460, 640], 120, fill=(70, 110, 170)); d.polygon([(200, 400), (320, 400), (260, 500)], fill=WHITE)
    f = rm.face("dad", 440); im.alpha_composite(f, (40, 20)); k = 440 / 230
    if mood == "angry":
        for x, sgn in ((88, 1), (142, -1)): d.line([40 + (x - 20) * k, 20 + (104 - 8 * sgn) * k, 40 + (x + 20) * k, 20 + (104 + 8 * sgn) * k], fill=INK, width=9)
        d.ellipse([40 + 96 * k, 20 + 166 * k, 40 + 134 * k, 20 + 196 * k], fill=(120, 30, 40))
    elif mood == "blush":
        for x in (62, 168): d.ellipse([40 + (x - 20) * k, 20 + 138 * k, 40 + (x + 20) * k, 20 + 162 * k], fill=(240, 90, 100))
        d.line([40 + 96 * k, 20 + 180 * k, 40 + 134 * k, 20 + 180 * k], fill=(170, 70, 70), width=7)
    return im.resize((int(520 * s), int(640 * s))) if s != 1 else im


def wallet(s=1.0):
    im = Image.new("RGBA", (360, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 40, 359, 259], 30, fill=(110, 70, 40)); d.rounded_rectangle([20, 0, 339, 120], 24, fill=(140, 90, 50))
    d.rounded_rectangle([20, 100, 339, 150], 10, fill=(90, 56, 30)); center(d, 180, 200, "ПУСТО", F("Black", 52), (255, 220, 160))
    return im.resize((int(360 * s), int(260 * s))) if s != 1 else im


def ringbox(open_=True, t=0.0, s=1.0):
    im = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 220, 380, 400], 30, fill=(200, 40, 70))
    if open_:
        d.rounded_rectangle([40, 60, 380, 220], 30, fill=(170, 30, 60)); d.rounded_rectangle([70, 90, 350, 210], 20, fill=(250, 240, 245))
        d.ellipse([150, 180, 270, 300], outline=(255, 200, 60), width=18); d.polygon([(210, 130), (240, 175), (210, 200), (180, 175)], fill=(190, 230, 255))
        for i in range(6):
            a = i / 6 * 6.28 + t * 2; r = 150 + 20 * math.sin(t * 6 + i)
            x, y = 210 + r * math.cos(a), 170 + r * .6 * math.sin(a); d.polygon([(x, y - 16), (x + 6, y), (x, y + 16), (x - 6, y)], fill=YEL)
    else:
        d.rounded_rectangle([40, 150, 380, 240], 30, fill=(170, 30, 60))
    return im.resize((int(420 * s), int(420 * s))) if s != 1 else im


def heart(s, col=PINK):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s * .55, s * .55], fill=col); d.ellipse([s * .45, 0, s, s * .55], fill=col)
    d.polygon([(s * .04, s * .38), (s * .96, s * .38), (s / 2, s * .95)], fill=col); return im


def cap_phone(t, reveal=False):
    im, d = phone_frame("My Capital", "декабрь · траты семьи", 620, 1100, GRN)
    rows = [("Такси", "Брат", 180, BLU), ("Подарки", "Сестра", 250, PINK), ("Мандарины", "Озод", 90, ORG)]
    for i, (a, who, w, col) in enumerate(rows):
        y = 240 + i * 150
        if t > i * .3:
            d.text((54, y), a, font=F("Bold", 36), fill=INK); d.text((54, y + 46), who, font=F("SemiBold", 26), fill=GREY)
            d.rounded_rectangle([300, y + 14, 300 + w * min(1, (t - i * .3) / .4), y + 60], 20, fill=col)
    y = 700
    if reveal:
        d.rounded_rectangle([30, y - 20, 590, y + 250], 30, fill=(255, 235, 235), outline=RED, width=6)
        d.text((60, y + 4), "Ювелирный", font=F("Black", 46), fill=INK); d.text((60, y + 64), "Покупатель: Папа", font=F("Bold", 34), fill=RED)
        d.rounded_rectangle([60, y + 130, 60 + 500 * min(1, t / .5), y + 200], 26, fill=RED)
        center(d, 310, y + 165, "ТРАТА №1", F("Black", 36), WHITE)
    elif t > 1.0:
        d.rounded_rectangle([30, y - 20, 590, y + 250], 30, fill=(235, 235, 240))
        center(d, 310, y + 110, "???", F("Black", 110), (150, 150, 160) if int(t * 4) % 2 else INK)
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); title(c, ["КТО ПОТРАТИЛ", "ВСЕ ДЕНЬГИ?!"], t, (130, 20, 30), 300, 88)
    paste_c(c, papa("angry"), 360, 900, .95 + .03 * math.sin(t * 12))
    paste_c(c, wallet(.75), 330, 1330, pop(t / .3))
    paste_c(c, SHK, 840, 1180, .4)
    if t > T * .55: paste_c(c, pill(["все смотрят", "на меня"], F("Bold", 40), INK, YEL + (255,)), 840, 740, pop((t - T * .55) / .3))
    return c


def s2(t, T):  # подозреваемые
    c = G_NOIR.copy(); title(c, ["ПОДОЗРЕВАЕМЫЕ"], t, (60, 40, 120), 280, 86)
    me = character("neutral", "down")
    cards = [(kid(GRN, "smile", 230), "Брат", "такси", BLU), (rm.face("sis", 230), "Сестра", "подарки", PINK), (me, "Я", "мандарины", ORG)]
    for i, (img, nm, sy, col) in enumerate(cards):
        tt = t - i * (T / 3.4)
        if tt > 0: paste_c(c, rp.sus_card(img, nm, sy, col), 200 + i * 340, 880, pop(tt / .3))
    if t > T * .75: paste_c(c, rm.mandarin(70, t), 880, 1230, pop((t - T * .75) / .3))
    return c


def s3(t, T):  # My Capital
    c = G_CAP.copy(); title(c, ["ОТКРЫВАЮ MY CAPITAL"], t, (20, 110, 60), 270, 74)
    paste_c(c, cap_phone(t), 380, 990, .78)
    paste_c(c, LAP[("neutral", talking(t) and t < T - .3)], 860, 1250, .3)
    return c


def s4(t, T):  # раскрытие
    c = G_CAP.copy(); title(c, ["ТРАТА №1 — ПАПА"], t, RED, 270, 80)
    paste_c(c, cap_phone(t + 2, reveal=True), 380, 990, .78)
    paste_c(c, papa("angry", .42), 860, 1240)
    if t > T * .4: paste_c(c, LAP[("wide", False)], 860, 760, .28)
    return c


def s5(t, T):  # папа краснеет
    c = G_GOLD.copy(); title(c, ["«ТИХО!", "ЭТО СЮРПРИЗ!»"], t, (150, 100, 10), 300, 80)
    paste_c(c, papa("blush"), W / 2, 880, .95)
    paste_c(c, ringbox(False), W / 2, 1330, .6)
    return c


def s6(t, T):  # мама
    c = G_PINK.copy(); title(c, ["КОЛЬЦО?! МНЕ?!"], t, (170, 40, 100), 280, 86)
    paste_c(c, ru.MOM[talking(t) and t < T - .3], 330, 900, .66)
    paste_c(c, ringbox(True, t), 800, 840, .8)
    for i in range(5):
        ph = (t * .6 + i * .2) % 1
        paste_c(c, heart(70 + 10 * i), 150 + i * 200, 1400 - 500 * ph, 1, 1 - ph)
    return c


def s7(t, T):  # финал
    c = G_GOLD.copy()
    paste_c(c, pill(["Отправь в семейный чат,", "где ищут, куда ушли деньги"], F("Black", 56), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 330, pop(t / .3))
    paste_c(c, ru.MOM[False], 260, 940, .5); paste_c(c, papa("blush", .5), 560, 980); paste_c(c, HAP, 850, 1000, .4)
    paste_c(c, ringbox(True, t, .4), 300, 1250)
    if t > .4: paste_c(c, pill(["Своё приложение? Пришлите ТЗ", "+998 90 970 06 03"], F("Bold", 40), WHITE, (20, 20, 24, 230), colors=[WHITE, YEL]), W / 2, 1480, pop((t - .4) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6, s7], OUT, os.path.dirname(os.path.abspath(OUT)) + "/papa_scenes", seed=1003, frames=fr, tail=1.3)
