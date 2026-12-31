"""r1 31.12 (12:40): «31 декабря. Бабушка-соседка накрыла стол на восьмерых… а сидит одна». Добрая история (соседи) + поворот, без двух цифр.
Несу соседке бабушке Рано плов → стол на 8, она одна → «внуки в Корее, накрыла по привычке» → одно сообщение в чат подъезда →
через 10 минут звонок, ещё, ещё: весь подъезд с салатами → «лучший Новый год за 10 лет» → идея приложения для дома (чат подъезда).
Голоса: Dmitry (n1,n2,n4–n6; atempo 1.3), бабушка inworld Svetlana (n3; 1.05). voice_dir: n1..n6.wav.
Usage: reel_neighbor.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_granny_call import granny

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("n1", "31 декабря. Несу соседке, бабушке Рано, тарелку плова от мамы.", "O"),
        ("n2", "Она открывает дверь — а там стол на восьмерых. И она… одна.", "O"),
        ("n3", "Внуки в Корее, сынок. Накрыла… по привычке.", "M"),
        ("n4", "Я пишу одно сообщение в чат нашего подъезда.", "O"),
        ("n5", "Через десять минут — звонок. Ещё один. И ещё! Весь подъезд — с салатами!", "O"),
        ("n6", "А бабушка Рано сказала: лучший Новый год за десять лет. Отправь в чат своего подъезда.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NIGHT = radial((6, 8, 22), (50, 70, 160), cy=0.42, r=1100).convert("RGBA")
G_WARM = radial((26, 14, 6), (200, 120, 40), cy=0.45, r=1100).convert("RGBA")
G_PUR = radial((14, 8, 30), (120, 60, 200), cy=0.42, r=1100).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
HAP = character("happy", "up"); SHK = character("shock", "down"); PHN = character("neutral", "phone"); WAVE = character("happy", "wave")
SAD = character("neutral", "down")
GR = {m: granny(m, 1.0, phone=False) for m in ("wait", "happy", "squint")}


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def plov(s=1.0):
    im = Image.new("RGBA", (300, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 60, 300, 170], fill=(240, 240, 245)); d.ellipse([20, 70, 280, 150], fill=(60, 120, 200))
    d.ellipse([40, 20, 260, 130], fill=(230, 170, 70))
    for x, y in [(80, 60), (140, 40), (190, 70), (120, 90), (210, 50)]: d.rounded_rectangle([x, y, x + 34, y + 14], 6, fill=(240, 110, 30))
    for x, y in [(100, 45), (170, 95), (230, 80)]: d.ellipse([x, y, x + 26, y + 22], fill=(130, 70, 40))
    return im.resize((int(300 * s), int(170 * s))) if s != 1 else im


def table(filled=0, s=1.0):
    """Длинный стол на 8: тарелки; filled — сколько блюд стоит (0..6)"""
    im = Image.new("RGBA", (1000, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 120, 980, 300], 30, fill=(250, 250, 255)); d.rectangle([20, 290, 980, 330], fill=(200, 60, 70))
    for x in (90, 900): d.rectangle([x, 320, x + 30, 420], fill=(110, 70, 40))
    for i in range(4):
        for row, y in ((0, 140), (1, 235)):
            x = 120 + i * 220; d.ellipse([x, y, x + 120, y + 50], fill=(235, 235, 240), outline=(200, 200, 210), width=3)
    dishes = [((240, 200, 90), "салат"), ((255, 140, 20), "мандар."), ((230, 170, 70), "плов"), ((200, 80, 80), "торт"), ((120, 200, 120), "зелень"), ((250, 220, 150), "самса")]
    for i in range(filled):
        x = 150 + i * 130; col = dishes[i][0]
        d.ellipse([x, 170, x + 110, 230], fill=(255, 255, 255)); d.ellipse([x + 12, 160, x + 98, 215], fill=col)
    return im.resize((int(1000 * s), int(420 * s))) if s != 1 else im


def door(open_=0.0):
    im = Image.new("RGBA", (520, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 519, 859], fill=(70, 50, 40)); d.rectangle([24, 24, 496, 859], fill=(255, 220, 150))
    w = int(472 * (1 - open_));
    if w > 8:
        d.rectangle([24, 24, 24 + w, 859], fill=(150, 90, 50)); (d.rectangle([44, 60, 4 + w, 400], outline=(120, 70, 40), width=6) if w > 60 else None)
        d.ellipse([w - 30, 440, w - 4, 466], fill=(240, 200, 90))
    center(d, 260, 110 if w < 300 else -100, "кв. 7", F("Black", 44), INK)
    return im


def bell(t):
    im = Image.new("RGBA", (420, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 419, 139], 40, fill=YEL); center(d, 210, 70, "ДИНЬ-ДОН!", F("Black", 60), INK)
    return im.rotate(math.sin(t * 30) * 6, expand=True, resample=Image.BICUBIC)


def home_chat(t, n_rep, typing=False):
    pw, ph = 860, 1000
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], 70, fill=(18, 18, 22)); d.rounded_rectangle([16, 16, pw - 17, ph - 17], 58, fill=(232, 236, 244))
    d.rounded_rectangle([16, 16, pw - 17, 150], 58, fill=PUR); d.rectangle([16, 100, pw - 17, 150], fill=PUR)
    d.text((60, 46), "Наш дом · подъезд 3", font=F("Black", 44), fill=WHITE); d.text((60, 104), "32 квартиры · 31 декабря", font=F("SemiBold", 26), fill=(220, 210, 255))
    im.alpha_composite(msg("Озод, кв. 8", "Кв. 7: бабушка одна. Идём?", PUR, w=780), (40, 180))
    reps = [("кв. 12", "Идём! Несу оливье", GRN), ("кв. 3", "А мы — самсу!", ORG), ("кв. 15", "У нас гитара", BLU), ("кв. 1", "И торт!", PINK)]
    for i in range(n_rep):
        im.alpha_composite(msg(*reps[i], w=600), (220, 400 + i * 140))
    if typing: im.alpha_composite(msg("кв. 12", "печатает" + "." * (1 + int(t * 4) % 3), GRN, w=440), (220, 400))
    return im


def s1(t, T):  # крючок: стол на 8, бабушка одна
    c = G_NIGHT.copy(); title(c, ["Стол на восьмерых.", "А БАБУШКА ОДНА"], t, RED, 300, 80)
    paste_c(c, table(0, .95), W / 2, 1180)
    paste_c(c, GR["wait"], W / 2, 900, .55)
    paste_c(c, plov(.7), 870, 650 + 8 * math.sin(t * 5), pop((t - .4) / .3))
    return c


def s2(t, T):  # дверь открывается
    c = G_WARM.copy(); title(c, ["31 ДЕКАБРЯ.", "СОСЕДКА, КВ. 7"], t, (150, 80, 20), 280, 80)
    op = min(1, max(0, (t - .3) / (T * .5)))
    paste_c(c, door(op), 330, 1050, .95)
    if op > .3: paste_c(c, GR["wait"], 330, 1150, .5 * min(1, op * 1.5))
    paste_c(c, SHK, 800, 1150, .45); paste_c(c, plov(.55), 820, 1040)
    if t > T * .6: paste_c(c, pill(["…стол на 8"], F("Black", 60), INK, YEL + (255,)), 760, 620, pop((t - T * .6) / .25))
    return c


def s3(t, T):  # внуки в Корее
    c = G_PUR.copy(); title(c, ["ВНУКИ ДАЛЕКО"], t, PINK, 280, 90)
    paste_c(c, GR["squint" if talking(t) and t < T - .3 else "wait"], 330, 1050, .9)
    paste_c(c, pill(["Корея — 5 000 км"], F("Bold", 46), INK, (255, 255, 255, 245)), 780, 620, pop((t - .3) / .3))
    paste_c(c, table(0, .45), 790, 1300)
    return c


def s4(t, T):  # одно сообщение
    c = G_NIGHT.copy(); title(c, ["ОДНО СООБЩЕНИЕ"], t, PUR, 270, 82)
    paste_c(c, home_chat(t, 0, typing=t > T * .55), W / 2, 1000, .86)
    paste_c(c, PHN, 900, 1460, .3)
    return c


def s5(t, T):  # весь подъезд
    c = G_RED.copy(); title(c, ["ДИНЬ-ДОН × 4"], t, (130, 20, 30), 270, 90)
    n = min(4, int(t / (T / 4.6)) + 1)
    paste_c(c, home_chat(t, n), 380, 960, .62)
    for i in range(n):
        paste_c(c, bell(t + i), 830, 560 + i * 190, .55)
    if t > T * .6: paste_c(c, pill(["весь подъезд — с салатами!"], F("Bold", 50), INK, YEL + (255,)), W / 2, 1430, pop((t - T * .6) / .25))
    return c


def s6(t, T):  # полный стол + финал
    c = G_GRN.copy()
    nb = [kid(GRN, "smile", 230, hair=(30, 20, 20)), kid(ORG, "smile", 200), kid(BLU, "smile", 230, hair=(80, 80, 85)), kid(PINK, "smile", 190)]
    for i, k in enumerate(nb):
        paste_c(c, k, [130, 320, 760, 950][i], 980, pop((t - i * .15) / .3))
    paste_c(c, GR["happy"], W / 2, 980, .5)
    paste_c(c, table(6, .95), W / 2, 1230)
    if t <= T * .5:
        paste_c(c, pill(["«Лучший Новый год", "за 10 лет»"], F("Black", 70), WHITE, (30, 110, 70, 255), colors=[WHITE, YEL]), W / 2, 330, pop(t / .3))
    else:
        paste_c(c, pill(["Отправь в чат", "своего подъезда"], F("Black", 66), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 330, pop((t - T * .5) / .3))
        paste_c(c, pill(["Приложение для вашего дома?", "Пришлите ТЗ · +998 90 970 06 03"], F("Bold", 38), WHITE, (20, 20, 24, 230), colors=[WHITE, YEL]), W / 2, 560, pop((t - T * .55) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/neighbor_scenes", seed=911, frames=fr, tail=1.2)
