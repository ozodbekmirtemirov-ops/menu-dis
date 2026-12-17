"""r1 17.12 (12:40): «Шкаф на заказ — а он на 10 см больше ниши?!» — формат «расследование» (ноутбук-детектив), идея приложения для мебельщика, ~23 с.
Шкаф не лезет → улики: 180 vs 190 на бумажке → приложение: размеры/фото/цвет + «Утверждаю» → статус, шкаф встал → CTA.
Usage: reel_wardrobe.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("w1", "Шкаф на заказ привезли. А он на 10 сантиметров больше ниши?!", "O"),
        ("w2", "Расследование! Клиент сказал: 180. Мастер записал: 190. На бумажке!", "L"),
        ("w3", "А если приложение? Размеры, фото ниши, цвет. Клиент нажал «Утверждаю» — и только потом пилят!", "O"),
        ("w4", "Видно всё: пилят, собирают, везут. Шкаф встал идеально. Дело закрыто!", "L"),
        ("w5", "Отправь другу, который делает мебель на заказ!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
DARK = rk.DARK
G_NOIR = radial((10, 12, 18), (70, 84, 120), cy=0.4, r=900).convert("RGBA")
SH = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone"); HAP = character("happy", "up")
WOOD, WOOD2, WOODD = (176, 118, 66), (198, 140, 84), (112, 70, 36)


def wardrobe(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 24], 12, fill=WOOD, outline=WOODD, width=7)
    for x in (30, w - 60): d.rectangle([x, h - 26, x + 30, h - 1], fill=WOODD)
    n = 3; q = (w - 40) / n
    for i in range(n):
        x = 20 + i * q; d.rounded_rectangle([x + 6, 24, x + q - 6, h - 48], 8, fill=WOOD2 if i != 1 else (206, 226, 240), outline=WOODD, width=5)
        if i == 1: d.line([x + 30, 150, x + q - 40, 60], fill=WHITE, width=8)
        else:
            hx = x + q - 26 if i == 0 else x + 20; d.rounded_rectangle([hx, h / 2 - 50, hx + 10, h / 2 + 30], 5, fill=(240, 210, 130))
    return im


def room(nw, nh=640, floor=1330):
    """Комната с нишей шириной nw"""
    c = Image.new("RGBA", (W, H), (222, 206, 186, 255)); d = ImageDraw.Draw(c)
    for x in range(0, W, 90): d.rectangle([x, 0, x + 44, floor], fill=(228, 213, 194))
    d.rectangle([0, floor, W, H], fill=(150, 104, 66))
    for y in range(floor, H, 90): d.line([0, y, W, y], fill=(130, 88, 54), width=5)
    x0 = W / 2 - nw / 2; d.rectangle([x0, floor - nh, x0 + nw, floor], fill=(120, 100, 84)); d.rectangle([x0, floor - nh, x0 + nw, floor - nh + 26], fill=(92, 76, 62))
    d.rectangle([x0, floor - nh, x0 + 18, floor], fill=(100, 84, 70))
    return c
ROOM = room(620); NICHE = Image.new("RGBA", (300, 240), (222, 206, 186, 255)); _d = ImageDraw.Draw(NICHE); _d.rectangle([0, 206, 300, 240], fill=(150, 104, 66)); _d.rectangle([50, 30, 250, 206], fill=(120, 100, 84))


def arrow(w, label, col):
    im = Image.new("RGBA", (w, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line([14, 84, w - 14, 84], fill=col, width=10)
    for a, b in ((6, 34), (w - 6, w - 34)): d.polygon([(a, 84), (b, 64), (b, 104)], fill=col)
    center(d, w / 2, 30, label, F("Black", 50), col); return im


def note():
    im = Image.new("RGBA", (470, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(10, 20), (440, 6), (462, 340), (400, 392), (24, 380)], fill=(255, 244, 190)); d.polygon([(400, 392), (396, 336), (462, 340)], fill=(226, 208, 140))
    d.text((60, 46), "Шкаф, 3 двери", font=F("Bold", 42), fill=(60, 60, 110)); d.text((60, 120), "ширина", font=F("SemiBold", 36), fill=(60, 60, 110))
    d.text((60, 170), "190", font=F("Black", 130), fill=(40, 40, 120)); d.ellipse([290, 210, 400, 320], outline=(170, 120, 70), width=9)
    return im.rotate(-5, expand=True, resample=Image.BICUBIC)


def lens(r=130):
    im = Image.new("RGBA", (r * 4, r * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = r * 1.2
    d.line([c + r * .7, c + r * .7, r * 2.5, r * 2.5], fill=(120, 72, 36), width=44)
    d.ellipse([c - r, c - r, c + r, c + r], fill=(200, 230, 255, 60), outline=(210, 214, 224), width=20); return im


def hat(w=330):
    """Шляпа детектива для ноутбука"""
    im = Image.new("RGBA", (400, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(90, 150), (112, 30), (170, 12), (200, 30), (230, 12), (288, 30), (310, 150)], fill=(96, 72, 54)); d.rectangle([94, 112, 306, 150], fill=(40, 30, 26)); d.ellipse([4, 128, 396, 188], fill=(110, 84, 62))
    return im.resize((w, int(200 * w / 400)), Image.LANCZOS)


def det(c, x, y, sc, expr, on):
    L = LAP[(expr, on)]; paste_c(c, L, x, y, sc); paste_c(c, hat(int(L.width * sc * .52)), x, y - L.height * sc * .5)


def app(k):
    im, d = phone_frame("Мебель · заказ 47", "Шкаф, 3 двери", accent=PUR)
    if k > .16: card(d, 40, 222, 540, 110, "Ширина ниши", "180 см", col=BLU)
    if k > .34:
        d.rounded_rectangle([40, 350, 580, 646], 28, fill=(228, 232, 240)); p = NICHE.resize((325, 260), Image.LANCZOS); im.alpha_composite(p, (147, 362))
        d.rounded_rectangle([218, 560, 402, 608], 14, fill=BLU); center(d, 310, 584, "180 см", F("Black", 32), WHITE)
    if k > .48:
        d.text((44, 666), "Цвет", font=F("Bold", 34), fill=INK)
        for i, col in enumerate([(240, 236, 228), WOOD2, (84, 54, 36), (70, 74, 84)]):
            d.rounded_rectangle([160 + i * 106, 660, 250 + i * 106, 730], 18, fill=col, outline=PUR if i == 1 else (210, 210, 216), width=8 if i == 1 else 3)
    ok = k > .7
    d.rounded_rectangle([40, 760, 580, 880], 34, fill=GRN if ok else PUR); center(d, 310, 820, "Утверждено ✓" if ok else "Утверждаю", F("Black", 50), WHITE)
    for i, s in enumerate(["Клиент: 180 ✓", "Мастер: 180 ✓"]):
        if ok: d.rounded_rectangle([40, 902 + i * 100, 580, 990 + i * 100], 24, fill=(222, 246, 228)); center(d, 310, 946 + i * 100, s, F("Bold", 38), (30, 130, 60))
    return im


def s1(t, T):
    c = ROOM.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    b = abs(math.sin(t * 5)) * 26
    paste_c(c, wardrobe(760, 620), W / 2 + 60, 1050 - b)
    paste_c(c, pill(["Шкаф на 10 см", "БОЛЬШЕ ниши?!"], F("Black", 86), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 290, pop((t + .12) / .28))
    if t > .8: paste_c(c, pill(["+10 см"], F("Black", 66), WHITE, RED + (255,)), 880, 660, pop((t - .8) / .2))
    paste_c(c, SH, 250, 1250 + math.sin(t * 10) * 6, 0.5)
    return c


def s2(t, T):
    c = G_NOIR.copy(); k = t / T
    paste_c(c, pill(["Дело № 10 см"], F("Black", 84), INK, YEL + (255,)), W / 2, 220, pop(t / .2))
    det(c, W / 2, 570, .5, "smug", talking(t) and t < T - .4)
    if k > .24:
        paste_c(c, kid(BLU, "smile", hair=(40, 28, 24)), 200, 960, 1.1, pop((k - .24) / .05)); paste_c(c, pill(["Клиент:", "«180 см»"], F("Black", 58), INK, WHITE + (255,), colors=[GREY, INK]), 560, 950, pop((k - .24) / .05))
    if k > .52:
        paste_c(c, note(), 330, 1310, pop((k - .52) / .05)); paste_c(c, pill(["Мастер:", "190?!"], F("Black", 62), WHITE, RED + (255,), colors=[WHITE, YEL]), 810, 1230, pop((k - .52) / .05))
    if k > .74: paste_c(c, lens(), 420 + math.sin(t * 5) * 30, 1400 + math.cos(t * 5) * 14, .8)
    return c


def s3(t, T):
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Сначала «Утверждаю» —", "потом пилят"], F("Black", 68), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 240, pop(t / .25))
    paste_c(c, app(k), 630, 1000, 0.84, min(1, t / .3)); paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):
    k = t / T
    if k < .46:
        c = DARK.copy(); paste_c(c, pill(["Где мой шкаф?"], F("Black", 82), WHITE, PUR + (255,)), W / 2, 250, pop(t / .2))
        for i, (s, e, col) in enumerate([("Утверждено", "180 см", BLU), ("Пилят", "сегодня, 11:20", ORG), ("Собирают", "фото от мастера", PINK), ("Везут", "будет в 15:00", GRN)]):
            a = [.0, .12, .22, .32][i]
            if k < a: continue
            y = 480 + i * 210; im = Image.new("RGBA", (900, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle([0, 0, 899, 179], 44, fill=WHITE); d.ellipse([30, 34, 142, 146], fill=col); center(d, 86, 90, str(i + 1), F("Black", 60), WHITE)
            d.text((180, 32), s, font=F("Black", 56), fill=INK); d.text((180, 106), e, font=F("SemiBold", 36), fill=GREY); center(d, 830, 90, "✓", F("Black", 64), GRN)
            paste_c(c, im, W / 2, y, pop((k - a) / .05 + .2))
        det(c, 850, 1390, .26, "smug", talking(t))
    else:
        u = t - T * .46; c = ROOM.copy()
        paste_c(c, wardrobe(590, 606), W / 2 + 6, 1028 - 300 * max(0, 1 - u / .25) ** 2)
        paste_c(c, pill(["Встал идеально ✓"], F("Black", 84), WHITE, GRN + (255,)), W / 2, 290, pop(u / .25))
        if u > .3: paste_c(c, arrow(600, "180 = 180", (20, 120, 60)), W / 2, 610)
        paste_c(c, HAP, 190, 1290 - abs(math.sin(u * 7)) * 26, 0.42); det(c, 880, 1330, .3, "smug", talking(t) and t < T - .4)
        if k > .78: paste_c(c, pill(["ДЕЛО ЗАКРЫТО"], F("Black", 72), WHITE, RED + (255,)).rotate(8, expand=True, resample=Image.BICUBIC), W / 2, 1010, pop((k - .78) / .05))
    return c


def s5(t, T):
    c = DARK.copy(); cta(c, ["Отправь другу,", "который делает", "мебель на заказ"], t, WAVE, size=84); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/wd_scenes", seed=613, frames=fr, tail=1.1)
