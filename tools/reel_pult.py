"""r2 31.12 (20:10): «23:55. До курантов 5 минут. Пульт пропал». Детектив с развязкой + семейный юмор, без двух цифр и без чата.
Брат «не брал», бабушка «только протирала», кот спит на диване → ноутбук-детектив: под котом пусто, 23:58 → открываю своё приложение —
пульт в телефоне, включаю, успели → мама открывает холодильник: пульт рядом с холодцом, папа «это я колу доставал» → «Отправь в семейный чат».
Голоса: Dmitry (p1,p2,p4–p6; atempo 1.3), ноутбук cartesia Alexei (p3; 1.25). voice_dir: p1..p6.wav.
Usage: reel_pult.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_mandarin as rm
from reel_granny_call import granny

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("p1", "23:55. До курантов пять минут. А пульт… пропал!", "O"),
        ("p2", "Брат: «я не брал». Бабушка: «я только протирала». А кот спит прямо на диване.", "O"),
        ("p3", "Под котом — пусто. Под подушками — пусто. 23:58!", "L"),
        ("p4", "Ладно! Открываю своё приложение — пульт в телефоне. Включаю!", "O"),
        ("p5", "Успели! А потом мама открыла холодильник… А там, рядом с холодцом, пульт. Папа: «А… это я колу доставал».", "O"),
        ("p6", "Отправь в семейный чат, где пульт вечно пропадает.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NIGHT = radial((6, 8, 22), (50, 70, 160), cy=0.42, r=1100).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_NOIR = radial((10, 10, 16), (80, 60, 120), cy=0.45, r=1000).convert("RGBA")
G_PUR = radial((14, 8, 30), (120, 60, 200), cy=0.42, r=1100).convert("RGBA")
G_ICE = radial((6, 16, 24), (60, 150, 200), cy=0.45, r=1100).convert("RGBA")
G_GOLD = radial((24, 18, 6), (200, 150, 30), cy=0.42, r=1100).convert("RGBA")
SHK = character("shock", "up"); PHN = character("happy", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")
GRAN = granny("squint", 1.0, phone=False)


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def clock(txt, col=RED, s=1.0):
    w = 560 if len(txt) <= 5 else 760
    im = Image.new("RGBA", (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 199], 40, fill=(12, 12, 16)); d.rounded_rectangle([0, 0, w - 1, 199], 40, outline=col, width=8)
    center(d, w / 2, 100, txt, F("Black", 120 if len(txt) <= 5 else 104), col)
    return im.resize((int(w * s), int(200 * s))) if s != 1 else im


def tv(on=False, t=0.0, s=1.0):
    im = Image.new("RGBA", (760, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 759, 450], 30, fill=(20, 20, 24)); d.rectangle([300, 450, 460, 490], fill=(40, 40, 46)); d.rectangle([220, 490, 540, 515], fill=(40, 40, 46))
    if on:
        d.rounded_rectangle([24, 24, 735, 426], 18, fill=(30, 60, 140))
        for i in range(14):
            a = i / 14 * 6.28 + t * 2; x, y = 380 + 260 * math.cos(a), 225 + 150 * math.sin(a)
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=[YEL, PINK, GRN, ORG][i % 4])
        center(d, 380, 190, "С НОВЫМ", F("Black", 72), WHITE); center(d, 380, 270, "2027 ГОДОМ!", F("Black", 72), YEL)
    else:
        d.rounded_rectangle([24, 24, 735, 426], 18, fill=(6, 6, 8)); center(d, 380, 225, "нет сигнала", F("SemiBold", 40), (90, 90, 100))
    return im.resize((int(760 * s), int(520 * s))) if s != 1 else im


def remote(s=1.0, rot=0):
    im = Image.new("RGBA", (120, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 119, 379], 40, fill=(30, 30, 36)); d.ellipse([38, 24, 82, 68], fill=RED)
    for r in range(5):
        for c_ in range(3): d.ellipse([18 + c_ * 32, 100 + r * 48, 42 + c_ * 32, 124 + r * 48], fill=(120, 120, 130))
    im = im.resize((int(120 * s), int(380 * s))) if s != 1 else im
    return im.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else im


def cat(sleep=True, s=1.0):
    im = Image.new("RGBA", (360, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im); col = (240, 150, 60)
    d.ellipse([60, 90, 330, 230], fill=col); d.ellipse([10, 60, 150, 190], fill=col)
    d.polygon([(22, 90), (40, 20), (78, 70)], fill=col); d.polygon([(82, 66), (122, 18), (138, 86)], fill=col)
    for x in (52, 108):
        if sleep: d.arc([x - 16, 110, x + 16, 134], 20, 160, fill=INK, width=5)
        else: d.ellipse([x - 10, 108, x + 10, 132], fill=INK)
    d.polygon([(74, 140), (86, 140), (80, 148)], fill=(220, 90, 100))
    d.arc([300, 120, 360, 230], 270, 90, fill=col, width=20)
    if sleep: d.text((150, 10), "z z", font=F("Black", 50), fill=WHITE)
    return im.resize((int(360 * s), int(240 * s))) if s != 1 else im


def sus_card(img, name, say, col, s=300):
    im = Image.new("RGBA", (s, 480), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, s - 1, 479], 34, fill=(255, 255, 255, 245))
    ic = img.copy(); ic.thumbnail((240, 230)); im.alpha_composite(ic, ((s - ic.width) // 2, 240 - ic.height))
    center(d, s / 2, 290, name, F("Black", 44), INK)
    d.rounded_rectangle([16, 340, s - 16, 450], 30, fill=col)
    lines = say.split("\n")
    for i, ln in enumerate(lines): center(d, s / 2, 395 + (i - (len(lines) - 1) / 2) * 42, ln, F("Black", 36), WHITE)
    return im


BRO = kid(GRN, "smile", 230); GR_FACE = rm.face("gran", 230)


def fridge(t, open_=1.0):
    im = Image.new("RGBA", (560, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 559, 899], 40, fill=(230, 236, 242)); d.rounded_rectangle([24, 24, 535, 875], 26, fill=(250, 252, 255))
    for y in (300, 560): d.rectangle([24, y, 535, y + 12], fill=(200, 210, 220))
    d.rounded_rectangle([60, 360, 260, 550], 20, fill=(240, 220, 200)); d.ellipse([80, 380, 240, 470], fill=(210, 180, 150))
    center(d, 160, 520, "холодец", F("Bold", 28), INK)
    d.rounded_rectangle([60, 120, 200, 290], 16, fill=(250, 230, 120)); center(d, 130, 260, "майонез", F("Bold", 24), INK)
    d.rounded_rectangle([370, 80, 450, 290], 20, fill=(200, 40, 40))
    im.alpha_composite(remote(.62, -70), (270, 380))
    if t > .4:
        r = 40 + 10 * math.sin(t * 8); d.ellipse([360 - r * 2, 450 - r, 500 + r * .3, 520 + r * .5], outline=RED, width=8)
    return im


def app_phone(t, on):
    im, d = phone_frame("Пульт", "сделал сам · ТВ в зале", 600, 1040)
    cx, cy = 300, 560; r = 170 + (8 * math.sin(t * 10) if not on else 0)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GRN if on else RED)
    d.arc([cx - 80, cy - 80, cx + 80, cy + 80], 300, 240, fill=WHITE, width=22); d.rectangle([cx - 11, cy - 110, cx + 11, cy - 10], fill=WHITE)
    center(d, cx, 820, "ВКЛЮЧЕНО" if on else "нажми", F("Black", 54), GRN if on else INK)
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); title(c, ["ДО КУРАНТОВ 5 МИНУТ.", "А ПУЛЬТ ПРОПАЛ!"], t, (130, 20, 30), 290, 72)
    paste_c(c, clock("23:55", RED if int(t * 3) % 2 else YEL), W / 2, 540, pop(t / .25))
    paste_c(c, tv(False), 380, 980, .8)
    paste_c(c, SHK, 860, 1180, .42)
    return c


def s2(t, T):  # подозреваемые
    c = G_NOIR.copy(); title(c, ["ПОДОЗРЕВАЕМЫЕ"], t, (60, 40, 120), 280, 86)
    cards = [(BRO, "Брат", "«не брал»", GRN), (GR_FACE, "Бабушка", "«только\nпротирала»", PINK), (cat(True), "Кот", "спит", ORG)]
    for i, (img, nm, sy, col) in enumerate(cards):
        tt = t - i * (T / 3.4)
        if tt > 0: paste_c(c, sus_card(img, nm, sy, col), 200 + i * 340, 860, pop(tt / .3))
    paste_c(c, clock("23:56", YEL, .6), W / 2, 1260)
    return c


def s3(t, T):  # детектив
    c = G_NOIR.copy(); title(c, ["ПОД КОТОМ — ПУСТО"], t, (60, 40, 120), 280, 80)
    paste_c(c, rm.sofa(0), W / 2, 1220)
    paste_c(c, cat(False, .9), 380 + 40 * min(1, t / 1.0), 1060)
    rm.detective(c, 780, 820, .45, talking(t) and t < T - .3, "wide")
    paste_c(c, rm.magnifier(200), 560 + 120 * math.sin(t * 2), 1120)
    if t > T * .5: paste_c(c, clock("23:58", RED, .7), W / 2, 520, pop((t - T * .5) / .25))
    return c


def s4(t, T):  # приложение-пульт
    on = t > T * .62
    c = (G_GOLD if on else G_PUR).copy(); title(c, ["ПУЛЬТ В ТЕЛЕФОНЕ"], t, PUR, 280, 80)
    paste_c(c, app_phone(t, on), 330, 960, .8)
    paste_c(c, tv(on, t, .5), 820, 760)
    paste_c(c, PHN if not on else HAP, 820, 1230, .36)
    if on: paste_c(c, clock("23:59:55", GRN, .5), 820, 480, pop((t - T * .62) / .25))
    return c


def s5(t, T):  # холодильник
    c = G_ICE.copy(); title(c, ["ВОТ ОН! В ХОЛОДИЛЬНИКЕ"], t, (20, 90, 150), 270, 70)
    paste_c(c, fridge(t), 330, 1000, .9)
    dad = kid(BLU, "smile", 230, hair=(70, 70, 75))
    if t > T * .55:
        paste_c(c, dad, 820, 1050, pop((t - T * .55) / .3))
        paste_c(c, pill(["«…это я колу", "доставал»"], F("Bold", 44), INK, YEL + (255,)), 800, 760, pop((t - T * .6) / .3))
    return c


def s6(t, T):  # финал
    c = G_GOLD.copy()
    paste_c(c, tv(True, t, .8), W / 2, 820)
    for i, k in enumerate([kid(GRN, "smile", 200), kid(BLU, "smile", 230, hair=(70, 70, 75)), kid(PINK, "smile", 210)]):
        paste_c(c, k, 250 + i * 290, 1260 - 30 * abs(math.sin(t * 6 + i)))
    paste_c(c, pill(["Отправь в семейный чат,", "где пульт вечно пропадает"], F("Black", 56), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 330, pop(t / .3))
    if t > .4: paste_c(c, pill(["Своё приложение? Пришлите ТЗ", "+998 90 970 06 03"], F("Bold", 38), WHITE, (20, 20, 24, 230), colors=[WHITE, YEL]), W / 2, 1480, pop((t - .4) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/pult_scenes", seed=919, frames=fr, tail=1.3)
