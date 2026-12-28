"""r1 28.12 (12:40): «Ташкент, 2050 год. А такси 31-го всё равно не найти». Мир «Ташкент 2050» + приключение, без шаблона двух цифр.
23:50 → летающее такси «поиск машины 40 мин, цена ×3» → ноутбук: «есть дедушкин Дамас 2026 года, летать не умеет, но старается» →
Дамас взлетает над Ташкентом, 23:59 — успели → «приложение для своего такси/доставки сделаем уже сегодня, пришлите ТЗ».
Голоса: Dmitry (a1, a5; atempo 1.4), ноутбук cartesia Alexei (a2, a4, a6; atempo 1.38). voice_dir: a1,a2,a4,a5,a6.wav.
Usage: reel_taxi2050.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
SUBS = [("a1", "2050 год. Ташкент. 31 декабря, без десяти двенадцать. Вызываю летающее такси…", "O"),
        ("a2", "Поиск машины… 40 минут. Цена — в три раза выше. С Новым годом!", "L"),
        ("a4", "Есть вариант. Дедушкин Дамас 2026 года. Летать не умеет… но очень старается.", "L"),
        ("a5", "23:59… Успели! Дамас, ты лучше любого робота!", "O"),
        ("a6", "Приложение для своего такси или доставки сделаем уже сегодня. Пришлите ТЗ.", "L")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NIGHT = radial((4, 6, 20), (60, 40, 140), cy=0.35, r=1200).convert("RGBA")
G_RED = radial((24, 6, 16), (170, 40, 80), cy=0.42, r=1100).convert("RGBA")
G_TEAL = radial((4, 14, 22), (20, 110, 140), cy=0.42, r=1100).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); PHN = character("neutral", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")
rnd = random.Random(7); STARS = [(rnd.randint(0, W), rnd.randint(0, 900), rnd.choice((2, 3, 4))) for _ in range(90)]


def city(c, t, glow=(0, 220, 255)):
    """Ночной Ташкент 2050: звёзды, телебашня, неоновые небоскрёбы, летающие машины."""
    d = ImageDraw.Draw(c)
    for x, y, r in STARS:
        a = 150 + int(100 * math.sin(t * 3 + x))
        d.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, a))
    base = 1560
    # телебашня
    tx = 760
    d.polygon([(tx - 70, base), (tx + 70, base), (tx + 12, base - 760), (tx - 12, base - 760)], fill=(40, 44, 80))
    d.ellipse([tx - 60, base - 620, tx + 60, base - 560], fill=(70, 80, 140)); d.ellipse([tx - 40, base - 460, tx + 40, base - 420], fill=(70, 80, 140))
    d.line([tx, base - 760, tx, base - 900], fill=(200, 200, 230), width=6)
    if int(t * 2) % 2 == 0: d.ellipse([tx - 10, base - 912, tx + 10, base - 892], fill=(255, 60, 60))
    rb = random.Random(3)
    for i in range(14):
        x = i * 82 - 20; h = rb.randint(220, 640); w = rb.randint(70, 110)
        if abs(x + w / 2 - tx) < 90: continue
        d.rectangle([x, base - h, x + w, base], fill=(20 + i % 3 * 6, 24, 54))
        d.line([x, base - h, x + w, base - h], fill=glow, width=4)
        for yy in range(base - h + 30, base - 20, 46):
            for xx in range(x + 14, x + w - 14, 26):
                if rb.random() < .5: d.rectangle([xx, yy, xx + 12, yy + 18], fill=(255, 220, 120))
    d.rectangle([0, base, W, H], fill=(10, 10, 24))
    for k in range(4):  # летающие машины
        x = (t * (160 + 60 * k) + k * 330) % (W + 300) - 150; y = 420 + k * 130
        d.rounded_rectangle([x, y, x + 120, y + 40], 18, fill=(80, 90, 120)); d.rectangle([x - 40, y + 14, x, y + 26], fill=(0, 220, 255, 160))


def clock(c, txt, x=W / 2, y=560, col=YEL):
    paste_c(c, pill([txt], F("Black", 120), INK, col + (255,), pad=(50, 18)), x, y)


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def taxi_phone(t, stage):
    im, d = phone_frame("Такси 2050", "летающее · эконом", 620, 1000, accent=PUR)
    d.ellipse([210, 300, 410, 500], outline=(200, 200, 210), width=14)
    a = (t * 400) % 360; d.arc([210, 300, 410, 500], a, a + 80, fill=PUR, width=14)
    center(d, 310, 580, "Поиск машины…", F("Bold", 44), INK)
    if stage >= 1:
        center(d, 310, 680, "40 мин", F("Black", 110), RED)
        d.rounded_rectangle([150, 790, 470, 900], 30, fill=(255, 230, 230)); center(d, 310, 845, "цена ×3", F("Black", 60), RED)
    return im


def damas(t, fly=0.0, s=1.0):
    """Белый Дамас-2026 с крыльями и реактивным выхлопом (fly 0..1)."""
    im = Image.new("RGBA", (760, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if fly > 0:
        f = int(60 + 40 * math.sin(t * 30))
        d.polygon([(30, 250), (30 - f * fly * 2, 230), (30 - f * fly * 2, 300), (30, 290)], fill=(255, 150, 40))
        d.polygon([(240, 180), (380, 40 - 30 * math.sin(t * 12)), (430, 180)], fill=(200, 210, 230))
    d.rounded_rectangle([40, 120, 660, 360], 60, fill=(240, 242, 246)); d.rounded_rectangle([40, 300, 660, 360], 30, fill=(200, 205, 215))
    d.polygon([(560, 130), (700, 230), (700, 330), (560, 330)], fill=(240, 242, 246))
    d.polygon([(575, 150), (680, 235), (575, 235)], fill=(120, 190, 240))
    for x in (90, 250, 400): d.rounded_rectangle([x, 150, x + 130, 235], 16, fill=(120, 190, 240))
    d.text((120, 255), "DAMAS · 2026", font=F("Black", 34), fill=(60, 60, 80))
    for x in (170, 560):
        d.ellipse([x - 55, 315, x + 55, 425], fill=(30, 30, 36)); d.ellipse([x - 25, 345, x + 25, 395], fill=(160, 160, 170))
    d.ellipse([675, 270, 705, 300], fill=(255, 240, 150))
    return im.resize((int(760 * s), int(460 * s))) if s != 1 else im


def fireworks(c, t):
    d = ImageDraw.Draw(c)
    for k, (cx, cy, col) in enumerate([(220, 380, PINK), (860, 330, YEL), (540, 250, BLU)]):
        r = ((t * 1.3 + k * .33) % 1) * 170
        for a in range(0, 360, 24):
            x = cx + r * math.cos(math.radians(a)); y = cy + r * math.sin(math.radians(a))
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=col)


def s1(t, T):  # крючок: 2050, 23:50, вызывает такси
    c = G_NIGHT.copy(); city(c, t)
    title(c, ["ТАШКЕНТ · 2050", "31 декабря"], t, PUR, 290, 92)
    clock(c, "23:50", W / 2, 560)
    paste_c(c, PHN, W / 2, 1180, .62)
    return c


def s2(t, T):  # 40 минут, ×3
    c = G_RED.copy(); title(c, ["Даже в 2050-м?!"], t, (130, 20, 40), 270, 90)
    paste_c(c, taxi_phone(t, 1 if t > .5 else 0), 380, 960, .82)
    paste_c(c, SHK, 860, 1240, .42)
    return c


def s3(t, T):  # дедушкин Дамас
    c = G_TEAL.copy(); title(c, ["План Б:", "ДЕДУШКИН ДАМАС"], t, ORG, 300, 88)
    k = min(1, max(0, (t - T * .45) / .6))
    paste_c(c, damas(t, fly=k), W / 2, 1000 - 60 * k + math.sin(t * 8) * 8 * k, 1.15)
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], 260, 1400, .42)
    if t > T * .55: paste_c(c, pill(["старается!"], F("Black", 56), INK, YEL + (255,)), 800, 1380, pop((t - T * .55) / .2))
    return c


def s4(t, T):  # летит над городом, 23:59
    c = G_NIGHT.copy(); fireworks(c, t); city(c, t, glow=(255, 90, 200))
    clock(c, "23:59", W / 2, 300, GRN)
    x = -500 + (W / 2 + 300) * ease(min(1, t / (T * .6)))
    paste_c(c, damas(t, fly=1, s=.9), x + 200, 860 + math.sin(t * 6) * 20, 1)
    paste_c(c, HAP, W / 2, 1360, .42)
    if t > T * .5: paste_c(c, pill(["УСПЕЛИ!"], F("Black", 90), WHITE, RED + (255,)), W / 2, 560, pop((t - T * .5) / .25))
    return c


def app_phone(t):
    im, d = phone_frame("Ваше такси", "приложение по вашему ТЗ", 620, 1000)
    rows = [("Машина", "Дамас · 3 мин", GRN), ("Цена", "фиксированная", BLU), ("Оплата", "Click / Payme", ORG), ("Водитель", "Дедушка ★5.0", PINK)]
    for i, (a, b, col) in enumerate(rows):
        if t > i * .45: card(d, 34, 230 + i * 165, 552, 140, a, b, col)
    return im


def s5(t, T):
    c = G_GRN.copy(); title(c, ["Своё такси?", "Пришлите ТЗ"], t, (30, 110, 70), 290, 84)
    paste_c(c, app_phone(t), 380, 960, .8)
    paste_c(c, WAVE, 860, 1180, .38)
    if t > T * .5:
        paste_c(c, pill(["Отправь другу, который", "31-го всегда ищет такси"], F("Bold", 44), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 1440, pop((t - T * .5) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/taxi_scenes", seed=839, frames=fr, tail=1.2)
