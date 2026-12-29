"""r1 29.12 (12:40): «Дедушка 70 лет впервые сам вызвал такси». Добрая история + поворот, без шаблона двух цифр.
Дедушке «кнопок много — пойду пешком», утренник у внучки через 20 мин → ноутбук делает экран с одной кнопкой «К внукам» →
успели, но дедушки в зале нет → выходит Дед Мороз в дедушкиных очках и подмигивает → «такси нужно было на работу: Дед Мороз — это он».
Голоса: Dmitry (g1 1.38, g2/g4/g6 1.45), ноутбук cartesia Alexei (g3, g5 atempo 1.4). voice_dir: g1..g6.wav.
Usage: reel_grandpa_taxi.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
from reel_dedmoroz import ded
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
SUBS = [("g1", "Дедушке семьдесят. И сегодня он впервые сам вызывает такси.", "O"),
        ("g2", "Он говорит: «В приложениях кнопок много, пойду пешком». А утренник у внучки через 20 минут!", "O"),
        ("g3", "Я сделал ему экран с одной кнопкой: «К внукам». Нажал — машина уже у подъезда.", "L"),
        ("g4", "Успели! Только в зале дедушки нет. И тут выходит Дед Мороз… и подмигивает мне.", "O"),
        ("g5", "Такси ему было нужно не к внукам, а на работу. Дед Мороз — это он!", "L"),
        ("g6", "Нужно приложение с одной кнопкой? Пришлите ТЗ. И отправь тому, чей дедушка — лучший Дед Мороз.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_BLU = radial((6, 10, 26), (40, 90, 200), cy=0.42, r=1100).convert("RGBA")
G_YEL = radial((24, 18, 6), (190, 140, 30), cy=0.45, r=1100).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_PUR = radial((14, 8, 30), (120, 60, 200), cy=0.42, r=1100).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SKIN = (236, 196, 160)
SHK = character("shock", "up"); PHN = character("neutral", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")


def glasses(d, y, cxs, col=(90, 70, 60), w=7, r=38):
    for cx in cxs: d.ellipse([cx - r, y - r * .85, cx + r, y + r * .85], outline=col, width=w)
    d.line([cxs[0] + r, y, cxs[1] - r, y], fill=col, width=w - 1)


def grandpa(mood="ok", s=1.0, phone=True):
    """Дедушка: тюбетейка (do'ppi), очки, белые усы, жилет; mood ok / squint / happy"""
    im = Image.new("RGBA", (520, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 400, 430, 760], 120, fill=(235, 235, 240)); d.polygon([(120, 430), (250, 430), (200, 760), (110, 760)], fill=(50, 60, 90))
    d.polygon([(400, 430), (270, 430), (320, 760), (410, 760)], fill=(50, 60, 90))
    d.ellipse([140, 110, 380, 400], fill=SKIN)
    d.ellipse([120, 220, 160, 290], fill=SKIN); d.ellipse([360, 220, 400, 290], fill=SKIN)
    d.chord([150, 60, 370, 200], 180, 360, fill=(20, 20, 24)); d.rectangle([150, 128, 370, 150], fill=(20, 20, 24))
    for x in range(175, 360, 45): d.ellipse([x, 96, x + 22, 118], fill=WHITE)
    for cx in (215, 305):
        if mood == "squint": d.line([cx - 18, 252, cx + 18, 252], fill=(40, 30, 30), width=8)
        elif mood == "happy": d.arc([cx - 20, 240, cx + 20, 270], 200, 340, fill=(40, 30, 30), width=8)
        else: d.ellipse([cx - 10, 242, cx + 10, 264], fill=(40, 30, 30))
    glasses(d, 252, (215, 305))
    d.ellipse([200, 300, 262, 336], fill=WHITE); d.ellipse([258, 300, 320, 336], fill=WHITE)
    if mood == "happy": d.arc([225, 320, 295, 370], 15, 165, fill=(160, 60, 60), width=8)
    else: d.line([240, 352, 280, 352], fill=(160, 60, 60), width=7)
    if phone:
        d.rounded_rectangle([200, 470, 320, 650], 18, fill=(30, 30, 36)); d.rounded_rectangle([210, 482, 310, 638], 12, fill=(120, 170, 255))
        d.ellipse([160, 600, 230, 670], fill=SKIN); d.ellipse([290, 600, 360, 670], fill=SKIN)
    return im.resize((int(520 * s), int(760 * s)), Image.LANCZOS) if s != 1 else im


def ded_wink(s=420, wink=True):
    """Дед Мороз в дедушкиных очках, подмигивает"""
    im = ded(300); d = ImageDraw.Draw(im)
    if wink:
        d.ellipse([118, 104, 140, 130], fill=SKIN); d.arc([116, 106, 142, 128], 200, 340, fill=(40, 30, 30), width=5)
    glasses(d, 117, (128, 172), w=4, r=19)
    return im.resize((s, int(420 * s / 300)), Image.LANCZOS)


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def taxi(s=1.0):
    im = Image.new("RGBA", (420, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 80, 410, 180], 40, fill=(255, 200, 40)); d.polygon([(90, 80), (140, 20), (290, 20), (340, 80)], fill=(255, 200, 40))
    d.polygon([(110, 78), (150, 32), (205, 32), (205, 78)], fill=(170, 210, 255)); d.polygon([(220, 78), (220, 32), (280, 32), (320, 78)], fill=(170, 210, 255))
    d.rounded_rectangle([170, 0, 250, 26], 8, fill=INK); center(d, 210, 12, "TAXI", F("Black", 18), (255, 200, 40))
    for x in (100, 320): d.ellipse([x - 40, 140, x + 40, 220], fill=INK); d.ellipse([x - 16, 164, x + 16, 196], fill=GREY)
    return im.resize((int(420 * s), int(220 * s))) if s != 1 else im


def busy_phone():
    im, d = phone_frame("Такси", "выберите тариф", 560, 900)
    for r in range(6):
        for k in range(4):
            x, y = 40 + k * 122, 200 + r * 110
            d.rounded_rectangle([x, y, x + 106, y + 90], 16, fill=[BLU, ORG, GRN, PINK, PUR, GREY][(r + k) % 6])
            center(d, x + 53, y + 45, ["эконом", "комфорт", "?", "промо", "%", "…"][(r * 4 + k) % 6], F("Bold", 20), WHITE)
    return im


def big_phone(pressed=False):
    im, d = phone_frame("Дедушка", "одна кнопка", 560, 900, accent=GRN)
    col = (30, 150, 70) if pressed else GRN
    d.rounded_rectangle([50, 240, 510, 700], 60, fill=col)
    center(d, 280, 420, "К ВНУКАМ", F("Black", 64), WHITE)
    center(d, 280, 520, "такси за 1 нажатие", F("SemiBold", 30), (220, 255, 230))
    if pressed: center(d, 280, 790, "Машина у подъезда", F("Bold", 34), (30, 120, 60))
    return im


def s1(t, T):  # крючок
    c = G_BLU.copy(); title(c, ["ДЕДУШКЕ 70.", "ПЕРВЫЙ РАЗ — ТАКСИ САМ"], t, RED, 330, 64)
    paste_c(c, grandpa("squint", .95), W / 2 - 40, 1010, 1)
    paste_c(c, taxi(.7), 850, 760, pop((t - .4) / .25))
    paste_c(c, PHN, 900, 1330, .3)
    return c


def s2(t, T):  # кнопок много
    c = G_RED.copy(); title(c, ["«КНОПОК МНОГО —", "ПОЙДУ ПЕШКОМ»"], t, (120, 20, 30), 300, 78)
    paste_c(c, busy_phone(), 330, 960, .78)
    paste_c(c, grandpa("squint", .62, phone=False), 820, 900, 1)
    if t > T * .45: paste_c(c, pill(["Утренник через 20 мин!"], F("Black", 52), INK, YEL + (255,)), W / 2, 1420, pop((t - T * .45) / .25))
    return c


def s3(t, T):  # одна кнопка
    c = G_GRN.copy(); title(c, ["ОДНА КНОПКА"], t, (30, 110, 70), 290, 96)
    pressed = t > T * .55
    paste_c(c, big_phone(pressed), 360, 960, .8)
    paste_c(c, grandpa("happy" if pressed else "ok", .5), 840, 820, 1)
    if pressed: paste_c(c, taxi(.6), 830, 1180, pop((t - T * .55) / .25))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], 840, 1420, .3)
    return c


def stage(c, t):
    d = ImageDraw.Draw(c)
    d.rectangle([0, 360, 170, 1480], fill=(150, 20, 40)); d.rectangle([W - 170, 360, W, 1480], fill=(150, 20, 40))
    d.rectangle([0, 340, W, 400], fill=(120, 14, 30)); d.rectangle([0, 1320, W, 1480], fill=(110, 70, 40))
    for i, x in enumerate([260, 420, 580, 740]): paste_c(c, kid([PINK, BLU, ORG, GRN][i], "smile", 150), x, 1260, 1)


def s4(t, T):  # дедушки нет → Дед Мороз
    c = G_PUR.copy(); stage(c, t)
    d = ImageDraw.Draw(c)
    if t < T * .45:
        title(c, ["А ГДЕ ДЕДУШКА?"], t, PINK, 520, 78)
        d.rounded_rectangle([440, 760, 640, 1000], 20, outline=WHITE, width=6); center(d, 540, 880, "?", F("Black", 120), WHITE)
    else:
        k = (t - T * .45) / .35
        paste_c(c, ded_wink(430, wink=(int(t * 3) % 2 == 0)), W / 2, 850, pop(k))
        paste_c(c, pill(["*подмигивает*"], F("Bold", 46), INK, YEL + (255,)), W / 2, 470, pop(k - .3))
    return c


def s5(t, T):  # разгадка
    c = G_RED.copy(); title(c, ["ДЕД МОРОЗ —", "ЭТО ОН!"], t, (150, 20, 40), 320, 92)
    paste_c(c, ded_wink(380, wink=False), 300, 960, 1)
    paste_c(c, pill(["="], F("Black", 120), WHITE, (0, 0, 0, 0)), W / 2, 960, pop((t - .3) / .2))
    paste_c(c, grandpa("happy", .62, phone=False), 790, 960, pop((t - .5) / .25))
    paste_c(c, pill(["Такси — на работу"], F("Black", 54), INK, YEL + (255,)), W / 2, 1380, pop((t - .8) / .25))
    return c


def s6(t, T):
    c = G_GRN.copy(); title(c, ["Приложение", "с одной кнопкой"], t, (30, 110, 70), 300, 74)
    paste_c(c, big_phone(True), 370, 930, .72)
    paste_c(c, WAVE, 850, 1000, .36)
    if t > T * .4:
        paste_c(c, pill(["Отправь тому, чей дедушка —", "лучший Дед Мороз"], F("Bold", 46), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 1370, pop((t - T * .4) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/gtaxi_scenes", seed=869, frames=fr, tail=0.9)
