"""r1 01.01.2027 (12:40): «1 января, 10:00. Дома все спят. Я — последний выживший». Приключение-пародия (фильм о выживании)
+ семейный поворот, без двух цифр. Вся семья «спит» на диване → ноутбук-«база» по рации: миссия — хлеб → на кухне посуда до потолка,
оливье на три дня, хлеба ноль → мама открывает глаза: «Кто первый встал — тот и моет посуду!» → все притворялись → My Week: «посуда — Озод»,
напоминание каждые 5 минут → «Отправь тому, кто 1 января моет посуду».
Голоса: Dmitry (v1, v3, v5, v7; atempo 1.3), ноутбук cartesia Alexei (v2, v6; 1.25), мама inworld Svetlana (v4; 1.1). voice_dir: v1..v7.wav.
Usage: reel_survivor.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_mandarin as rm
import reel_uborka as ru
from reel_kit_ep1 import app_icon

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("v1", "1 января. 10 утра. Все спят… Я — последний выживший.", "O"),
        ("v2", "База на связи. Твоя миссия — найти хлеб. Осторожно: кухня!", "L"),
        ("v3", "Посуда до потолка… Оливье на три дня… А хлеба — ноль!", "O"),
        ("v4", "Мама: «Ага! Кто первый встал — тот и моет посуду!»", "M"),
        ("v5", "Так вот почему все «спали»!", "O"),
        ("v6", "My Week: посуда — Озод. Напоминание каждые 5 минут.", "L"),
        ("v7", "Отправь тому, кто 1 января моет посуду!", "O")]
LINES = [(f"{VD}/{n}.wav", s, "L" if w == "L" else "O") for n, s, w in SUBS]
G_DAWN = radial((8, 10, 22), (70, 90, 150), cy=0.42, r=1100).convert("RGBA")
G_GREEN = radial((6, 18, 12), (40, 150, 90), cy=0.45, r=1000).convert("RGBA")
G_KITCH = radial((24, 16, 8), (190, 120, 40), cy=0.45, r=1100).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_PUR = radial((14, 8, 30), (120, 60, 200), cy=0.42, r=1100).convert("RGBA")
SHK = character("shock", "down"); SAD = character("sad", "phone"); HAP = character("happy", "wave"); NEU = character("neutral", "phone")
SKIN = (240, 198, 164)


def title(c, lines, t, bg=RED, y=300, size=82):
    sh = math.sin(t * 40) * 8 if t < .6 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def sleepy(kind, s=200, awake=False):
    im = rm.face(kind, s)
    if not awake:
        d = ImageDraw.Draw(im); k = s / 230
        for x in (88, 142):
            d.ellipse([(x - 14) * k, 112 * k, (x + 14) * k, 144 * k], fill=SKIN)
            d.arc([(x - 13) * k, 112 * k, (x + 13) * k, 136 * k], 20, 160, fill=INK, width=max(3, int(5 * k)))
    else:
        d = ImageDraw.Draw(im); k = s / 230
        for x in (88, 142): d.line([(x - 16) * k, 104 * k, (x + 12) * k, 110 * k], fill=INK, width=max(3, int(5 * k)))  # хитрые брови
    return im


def family_sofa(t, awake=False):
    im = Image.new("RGBA", (W, 760), (0, 0, 0, 0))
    im.alpha_composite(rm.sofa(0), (0, 240))
    for i, (kind, x) in enumerate([("dad", 250), ("sis", 540), ("gran", 830)]):
        bob = 0 if awake else 6 * math.sin(t * 2.5 + i)
        f = sleepy(kind, 210, awake); im.alpha_composite(f, (x - 105, int(150 + bob)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 330, 970, 480], 50, fill=(90, 130, 200))  # одеяло
    for i in range(6): d.line([180 + i * 140, 350, 150 + i * 140, 470], fill=(70, 105, 170), width=10)
    if not awake:
        for i, x in enumerate((300, 590, 880)):
            ph = (t * .8 + i * .33) % 1
            d.text((x + 30 * ph, 120 - 110 * ph), "Z", font=F("Black", int(40 + 30 * ph)), fill=(255, 255, 255, int(255 * (1 - ph))))
    return im


def radio(s=1.0):
    im = Image.new("RGBA", (200, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([120, 0, 140, 110], fill=(50, 50, 56)); d.rounded_rectangle([20, 90, 180, 419], 34, fill=(40, 44, 40))
    d.rounded_rectangle([44, 120, 156, 200], 14, fill=(120, 200, 120))
    for r in range(4): d.line([50, 240 + r * 30, 150, 240 + r * 30], fill=(20, 20, 20), width=10)
    d.ellipse([78, 350, 122, 394], fill=RED)
    return im.resize((int(200 * s), int(420 * s))) if s != 1 else im


def bread(s=1.0, cross=False):
    im = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([10, 30, 290, 270], fill=(214, 150, 70)); d.ellipse([70, 80, 230, 220], fill=(236, 190, 110))
    for i in range(12):
        a = i / 12 * 6.28; d.ellipse([150 + 40 * math.cos(a) - 6, 150 + 40 * math.sin(a) - 6, 150 + 40 * math.cos(a) + 6, 150 + 40 * math.sin(a) + 6], fill=(150, 90, 40))
    if cross:
        d.line([20, 20, 280, 280], fill=RED, width=26); d.line([280, 20, 20, 280], fill=RED, width=26)
    return im.resize((int(300 * s), int(300 * s))) if s != 1 else im


def dish_tower(t, n=13):
    im = Image.new("RGBA", (420, 1100), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(n):
        y = 1060 - i * 78; sw = math.sin(t * 3 + i * .5) * i * 2.2
        cols = [(245, 245, 250), (200, 225, 255), (255, 220, 200)]
        d.ellipse([40 + sw, y - 30, 380 + sw, y + 30], fill=cols[i % 3], outline=(150, 150, 170), width=4)
        d.ellipse([110 + sw, y - 14, 310 + sw, y + 14], outline=(190, 190, 205), width=3)
    return im


def olivie(s=1.0):
    im = Image.new("RGBA", (300, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.pieslice([0, -100, 300, 200], 0, 180, fill=(120, 170, 230)); d.ellipse([10, 10, 290, 80], fill=(246, 232, 170))
    for i in range(18):
        x, y = 40 + (i * 53) % 220, 20 + (i * 29) % 45
        d.rectangle([x, y, x + 14, y + 14], fill=[(110, 180, 80), (240, 150, 60), (250, 250, 240)][i % 3])
    center(d, 150, 140, "оливье", F("Black", 38), WHITE)
    return im.resize((int(300 * s), int(200 * s))) if s != 1 else im


def mw_phone(t):
    im, d = phone_frame("My Week", "1 января · семья", 620, 1040)
    rows = [("посуда — Озод", "10:05 · каждые 5 мин", RED), ("плов — Мама", "13:00", ORG), ("чай — Бабушка", "15:00", GRN), ("спать дальше — Папа", "весь день", BLU)]
    for i, (a, b, col) in enumerate(rows):
        if t > i * .35: card(d, 34, 230 + i * 165, 552, 140, b, a, col, RED if i == 0 else INK)
    return im


def s1(t, T):  # крючок
    c = G_DAWN.copy(); title(c, ["1 ЯНВАРЯ, 10:00.", "Я — ПОСЛЕДНИЙ ВЫЖИВШИЙ"], t, (40, 60, 120), 300, 58)
    paste_c(c, family_sofa(t), W / 2, 900)
    paste_c(c, SHK, 860 - 20 * min(1, t / 1.5), 1390, .36)
    return c


def s2(t, T):  # база на связи
    c = G_GREEN.copy(); title(c, ["БАЗА НА СВЯЗИ"], t, (20, 100, 60), 280, 86)
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], 340, 820, .5)
    paste_c(c, radio(.9), 800, 820)
    if t > T * .35:
        paste_c(c, pill(["МИССИЯ:", "НАЙТИ ХЛЕБ"], F("Black", 64), INK, YEL + (255,), colors=[GREY, INK]), W / 2, 1150, pop((t - T * .35) / .3))
        paste_c(c, bread(.6), W / 2, 1380, pop((t - T * .45) / .3))
    return c


def s3(t, T):  # кухня
    c = G_KITCH.copy(); title(c, ["ХЛЕБА — НОЛЬ!"], t, (150, 60, 20), 280, 86)
    paste_c(c, dish_tower(t), 260, 1000, .95)
    for i in range(3):
        if t > T * (.25 + i * .12): paste_c(c, olivie(.75), 760, 720 + i * 170, pop((t - T * (.25 + i * .12)) / .25))
    if t > T * .65: paste_c(c, bread(.55, True), 760, 1250, pop((t - T * .65) / .25))
    paste_c(c, SHK, 800, 1440, .3)
    return c


def s4(t, T):  # поворот: мама
    c = G_RED.copy(); title(c, ["ВСЕ ПРОСНУЛИСЬ!"], t, (130, 20, 30), 270, 84)
    paste_c(c, ru.MOM[talking(t) and t < T - .3], W / 2, 860, .78)
    if t > T * .3:
        paste_c(c, pill(["Кто первый встал —", "тот и моет посуду!"], F("Black", 60), INK, WHITE + (255,), colors=[INK, RED]), W / 2, 1380, pop((t - T * .3) / .3))
    return c


def s5(t, T):  # все притворялись
    c = G_PUR.copy(); title(c, ["ТАК ВОТ ПОЧЕМУ", "ВСЕ «СПАЛИ»!"], t, PUR, 300, 74)
    paste_c(c, family_sofa(t, awake=True), W / 2, 920)
    paste_c(c, SHK, 860, 1400, .34)
    return c


def s6(t, T):  # My Week
    c = G_PUR.copy(); title(c, ["ПОСУДА — ОЗОД"], t, RED, 270, 84)
    paste_c(c, mw_phone(t), 360, 930, .72)
    paste_c(c, app_icon(150), 840, 640)
    paste_c(c, SAD, 850, 1120, .32)
    if t > T * .5: paste_c(c, notif("Посуда! Уже 10:10", "My Week · напоминание", "!", RED, 880), W / 2, 1400, pop((t - T * .5) / .3))
    return c


def s7(t, T):  # финал
    c = G_GREEN.copy()
    paste_c(c, pill(["Отправь тому, кто", "1 января моет посуду"], F("Black", 64), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 330, pop(t / .3))
    paste_c(c, dish_tower(t, 9), 270, 1000, .8)
    paste_c(c, HAP, 760, 1020, .45)
    if t > .4: paste_c(c, pill(["Своё приложение? Пришлите ТЗ", "+998 90 970 06 03"], F("Bold", 40), WHITE, (20, 20, 24, 230), colors=[WHITE, YEL]), W / 2, 1500, pop((t - .4) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6, s7], OUT, os.path.dirname(os.path.abspath(OUT)) + "/surv_scenes", seed=1001, frames=fr, tail=1.3)
