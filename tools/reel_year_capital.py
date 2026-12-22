"""r2 22.12 (20:10, главный): «2026 заканчивается — ты стал богаче или беднее?!» — итог года + витрина My Capital, ~22 с.
Календарь 31 декабря → доллары в шкафу, мамино золото, Humo, машина — «как посчитать всё сразу?» → в голове каждый раз другая цифра →
My Capital: январь и декабрь рядом, ▲/▼ по каждому активу, итог года → «Отправь другу, который каждый год обещает начать копить».
Курс конкретной цифрой НЕ называем, советов не даём. Usage: reel_year_capital.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_jacket_money import bill
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("c1", "2026-й заканчивается. А я стал богаче — или беднее?!", "O"),
        ("c2", "Доллары в шкафу, мамино золото, карта Humo, машина. Как посчитать всё сразу?", "L"),
        ("c3", "Обычно считаешь в голове — и каждый раз выходит другая цифра!", "O"),
        ("c4", "В My Capital всё на одном экране: январь и декабрь рядом. Видно, что выросло, а что подешевело.", "L"),
        ("c5", "Отправь другу, который каждый год обещает: «С нового года начну копить»!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
GOLD = (230, 190, 40)
G_NY = radial((8, 10, 22), (40, 70, 170), cy=0.42, r=1050).convert("RGBA")
G_ORG = radial((14, 10, 6), (150, 80, 20), cy=0.42, r=1000).convert("RGBA")
G_PUR = radial((14, 8, 26), (110, 60, 200), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone"); THINK = character("neutral", "down")


def cal31(s=1.0):
    im = Image.new("RGBA", (380, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 379, 379], 44, fill=WHITE); d.rounded_rectangle([0, 0, 379, 110], 44, fill=RED); d.rectangle([0, 60, 379, 110], fill=RED)
    center(d, 190, 56, "ДЕКАБРЬ 2026", F("Black", 36), WHITE); center(d, 190, 240, "31", F("Black", 170), INK)
    return im


def snow(c, t, n=40):
    d = ImageDraw.Draw(c)
    for i in range(n):
        x = (i * 137 + math.sin(t + i) * 30) % W; y = (i * 211 + t * (60 + i % 5 * 20)) % H
        r = 4 + i % 4 * 2; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 170))


def s1(t, T):
    c = G_NY.copy(); snow(c, t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["2026 заканчивается —", "ты богаче или беднее?!"], F("Black", 68), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 250, pop((t + .12) / .28))
    paste_c(c, cal31(), 300, 720, pop((t - .3) / .25) * .9)
    paste_c(c, pill(["▲ богаче?"], F("Black", 56), WHITE, GRN + (255,)), 790, 620, pop((t - .7) / .2))
    paste_c(c, pill(["▼ беднее?"], F("Black", 56), WHITE, RED + (255,)), 790, 800, pop((t - 1.0) / .2))
    z = max(0, min(1, (1.3 - t) / .3))
    paste_c(c, SHK, W / 2 + 280 * (1 - z), 1340 - 90 * z + math.sin(t * 10) * 6, 0.4 + .34 * z)
    return c


SPOTS = [("$ в шкафу", GRN, (270, 520)), ("Мамино золото", GOLD, (790, 470)), ("Карта Humo", BLU, (300, 760)), ("Машина", ORG, (800, 880))]


def s2(t, T):
    c = G_ORG.copy()
    paste_c(c, pill(["Как посчитать", "всё сразу?"], F("Black", 74), WHITE, PUR + (255,)), W / 2, 240, pop(t / .3))
    for i, (s, col, (x, y)) in enumerate(SPOTS):
        k = (t - .2 - i * T * .14) / .3
        if k > 0: paste_c(c, pill([s], F("Black", 56), INK if col in (GOLD, ORG) else WHITE, col + (255,)), x, y + math.sin(t * 3 + i) * 10, pop(k))
    paste_c(c, bill(), W / 2, 1080, 0.7, min(1, t / .3))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 230, 1390, 0.28)
    paste_c(c, character("shock", "down"), 820, 1380, 0.36)
    return c


GUESS = ["≈ 120 млн?", "≈ 95 млн?", "≈ 140 млн?", "≈ 110 млн?"]


def s3(t, T):
    c = G_PUR.copy(); k = t / T
    paste_c(c, pill(["Считаю в голове…"], F("Black", 72), WHITE, (0, 0, 0, 0)), W / 2, 230, pop(t / .25))
    g = GUESS[min(3, int(k * 4))]
    paste_c(c, pill([g], F("Black", 96), INK, YEL + (255,)), W / 2 + math.sin(t * 30) * 6, 560, pop((k * 4 % 1) / .15))
    paste_c(c, pill(["каждый раз", "другая цифра"], F("Bold", 50), WHITE, RED + (255,)), W / 2, 790, pop((k - .45) / .1))
    paste_c(c, THINK, W / 2, 1270 + math.sin(t * 5) * 6, 0.5)
    return c


ROWS = [("Доллары · шкаф", "$2 000", "$2 300", "▲"), ("Золото · мамино", "30 г", "35 г", "▲"),
        ("Карта Humo", "4 млн", "6,5 млн", "▲"), ("Машина", "150 млн", "135 млн", "▼")]


def cap_year(k):
    im, d = phone_frame("My Capital", "итог года · в сумах", accent=GRN)
    d.text((300, 196), "янв", font=F("Bold", 28), fill=(140, 140, 150)); d.text((440, 196), "дек", font=F("Bold", 28), fill=(140, 140, 150))
    for i, (a, v1, v2, m) in enumerate(ROWS):
        if k > .05 + i * .14:
            y = 240 + i * 150; up = m == "▲"; col = GRN if up else RED
            d.rounded_rectangle([40, y, 580, y + 130], 28, fill=WHITE, outline=(230, 230, 236), width=2)
            d.rounded_rectangle([62, y + 26, 72, y + 104], 5, fill=col)
            d.text((92, y + 18), a, font=F("SemiBold", 28), fill=(150, 150, 160))
            d.text((92, y + 62), v1, font=F("Bold", 34), fill=(150, 150, 160)); d.text((290, y + 62), "→", font=F("Bold", 34), fill=(150, 150, 160))
            d.text((340, y + 62), v2, font=F("Bold", 34), fill=INK); d.text((520, y + 58), m, font=F("Black", 42), fill=col)
    if k > .75:
        d.rounded_rectangle([40, 870, 580, 1060], 28, fill=INK)
        d.text((70, 894), "Итог 2026", font=F("SemiBold", 30), fill=(170, 170, 180))
        d.text((70, 942), "▲ +18 млн сум", font=F("Black", 58), fill=(120, 230, 140))
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Январь и декабрь", "рядом"], F("Black", 72), WHITE, GRN + (255,), colors=[WHITE, YEL]), W / 2, 210, pop(t / .25))
    paste_c(c, cap_year(k), 620, 1000, 0.86, min(1, t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 180, 1400, 0.28)
    return c


def s5(t, T):
    c = rk.DARK.copy(); snow(c, t, 25)
    cta(c, ["Отправь другу, который", "каждый год обещает:", "«С нового года начну копить»"], t, WAVE, size=64); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/year_scenes", seed=727, frames=fr, tail=1.3)
