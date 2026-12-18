"""r2 18.12 (20:10, главный): «Родительский чат: 312 сообщений — а когда утренник?!» — ситуация + идея приложения класса, ~23.5 с.
Счётчик непрочитанных растёт, мамы в шоке → стикеры/«спасибо»/«сколько сдавать?» заваливают главное → приложение:
закреп «Утренник 23.12, 10:00, костюм снежинки» → «Прочитано» 28/30 + напоминание → CTA «Отправь маме…».
Usage: reel_parentchat.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_gap import lady, COLS as LCOLS, HAIR
from reel_santa import snow
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("p1", "Родительский чат: 312 сообщений! А когда утренник — так никто и не понял?!", "O"),
        ("p2", "Тут стикеры, «спасибо», «а сколько сдавать?» — и где-то потерялось главное.", "L"),
        ("p3", "А если приложение класса? Утренник — 23-го, в 10:00. Костюм снежинки. И всё закреплено сверху!", "O"),
        ("p4", "Нажала «Прочитано» — видно, кто знает. Не прочитала — придёт напоминание.", "L"),
        ("p5", "Отправь маме, у которой в чате класса 300 непрочитанных!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_BLU = radial((8, 12, 28), (40, 100, 200), cy=0.45, r=1050).convert("RGBA")
G_ORG = radial((18, 10, 6), (170, 90, 24), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone"); HAP = character("happy", "up")
MOMS = {m: [lady(LCOLS[i % 5], HAIR[(i * 3) % 5], m) for i in range(4)] for m in ("wow", "smile", "sad")}
VIO = (150, 110, 255)
SPAM = [("Дилноза", "Спасибо!", PINK), ("Нодира", "+", VIO), ("Шахноза", "А сколько сдавать?", ORG), ("Малика", "Кто знает?", BLU),
        ("Севара", "Спасибо большое!", GRN), ("Лола", "+", PINK), ("Зарина", "А костюм какой?", ORG), ("Гулноза", "Спасибо)))", VIO)]


def badge(n, s=1.0):
    txt = str(n); f = F("Black", 92); w = max(200, 70 * len(txt) + 80)
    im = Image.new("RGBA", (w, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, 169], 85, fill=RED); center(d, w / 2, 85, txt, f, WHITE)
    return im.resize((int(w * s), int(170 * s)), Image.LANCZOS)


def sticker(k, s=150):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); col = [ORG, PINK, GRN, BLU][k % 4]
    d.ellipse([10, 10, 150, 150], fill=col); d.ellipse([48, 56, 66, 80], fill=INK); d.ellipse([94, 56, 112, 80], fill=INK)
    d.arc([46, 70, 114, 124], 15, 165, fill=INK, width=8); return im.resize((s, s), Image.LANCZOS)


def chat_wall(c, t, y0=470, n=8, speed=5.5, hide=None):
    """Летящие сообщения чата; hide — ничего, просто плотнее"""
    k = int(t * speed)
    for j in range(min(n, k + 1)):
        i = (k - j) % len(SPAM); y = y0 + j * 150 - (t * speed % 1) * 150 * 0
        nm, tx, col = SPAM[i]
        if j % 3 == 2: paste_c(c, sticker(i), 230 if j % 2 else 850, y, 0.9)
        else: paste_c(c, msg(nm, tx, col, w=760), W / 2 + (60 if j % 2 else -60), y, 0.9)


def s1(t, T):
    c = G_BLU.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["312 сообщений —", "а когда утренник?!"], F("Black", 80), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 270, pop((t + .12) / .28))
    n = int(40 + min(1, t / (T * .7)) * 272)
    paste_c(c, badge(n), 880, 500, pop(t / .15) * (1 + .06 * math.sin(t * 14)))
    for i in range(4): paste_c(c, MOMS["wow"][i], 160 + i * 250, 1200 + math.sin(t * 6 + i) * 8, 0.95, min(1, max(0, (t - .5 - i * .15) / .2)))
    z = max(0, min(1, (1.3 - t) / .3))  # первая секунда — герой крупно
    paste_c(c, SHK, W / 2 - 200 * (1 - z), 1050 - 80 * (1 - z) + math.sin(t * 10) * 6, 0.36 + .38 * z, 1 if z > 0 else 0)
    if z <= 0: paste_c(c, notif(f"{n} непрочитанных", "Родители 7«Б» · чат класса", "!", RED, w=860), W / 2 - 40, 740, 1)
    return c


def s2(t, T):
    c = G_ORG.copy(); k = t / T
    paste_c(c, pill(["Где главное?!"], F("Black", 84), WHITE, (24, 24, 32, 255)), W / 2, 240, pop(t / .2))
    chat_wall(c, t, 460, 6)
    paste_c(c, badge(312, .7), 960, 340, 1)
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 860, 1480, 0.3)
    return c


def app(k):
    im, d = phone_frame("Класс 7«Б»", "Родители · 30", accent=BLU)
    d.rounded_rectangle([40, 222, 580, 600], 34, fill=BLU)
    d.text((70, 246), "ЗАКРЕПЛЕНО", font=F("Bold", 30), fill=(210, 230, 255))
    d.text((70, 292), "Утренник", font=F("Black", 70), fill=WHITE)
    rows = [("23 декабря · 10:00", .18), ("Актовый зал", .34), ("Костюм снежинки", .5)]
    for i, (s, a) in enumerate(rows):
        if k > a: d.rounded_rectangle([64, 390 + i * 66, 556, 446 + i * 66], 20, fill=(255, 255, 255, 60)); d.text((88, 398 + i * 66), s, font=F("Bold", 36), fill=WHITE)
    for i, (nm, tx, col) in enumerate(SPAM[:4]):
        d.rounded_rectangle([40, 630 + i * 110, 580, 724 + i * 110], 26, fill=(238, 238, 244)); d.text((64, 644 + i * 110), nm, font=F("Bold", 26), fill=col); d.text((64, 680 + i * 110), tx, font=F("SemiBold", 32), fill=(110, 110, 120))
    return im


def s3(t, T):
    c = snow(G_BLU.copy(), t); k = t / T
    paste_c(c, pill(["Главное — сверху"], F("Black", 82), WHITE, BLU + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, app(k), 620, 1010, 0.84, min(1, t / .3)); paste_c(c, PH, 180, 1340, 0.3)
    if k > .62: paste_c(c, pill(["Костюм: снежинка"], F("Black", 54), INK, WHITE + (255,)), W / 2, 400, pop((k - .62) / .08))
    return c


def readers(k):
    im = Image.new("RGBA", (900, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 519], 44, fill=(255, 255, 255, 250))
    n = min(28, int(4 + k * 40)); d.text((40, 30), "Прочитали", font=F("Bold", 40), fill=GREY); d.text((40, 82), f"{n} из 30", font=F("Black", 84), fill=INK)
    for i in range(30):
        x, y = 40 + (i % 10) * 84, 220 + (i // 10) * 96; ok = i < n
        d.ellipse([x, y, x + 70, y + 70], fill=GRN if ok else (225, 225, 232)); center(d, x + 35, y + 35, "✓" if ok else "", F("Black", 40), WHITE)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Кто прочитал — видно"], F("Black", 76), WHITE, GRN + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, readers(k), W / 2, 640, pop(t / .25))
    if k > .5: paste_c(c, notif("Утренник завтра в 10:00", "Класс 7«Б» · напоминание", "!", ORG, w=900), W / 2, 1040, pop((k - .5) / .06))
    if k > .5:
        for i in range(2): paste_c(c, MOMS["smile"][i + 1], 330 + i * 420, 1330, 0.9, min(1, (k - .5) / .1))
    paste_c(c, HAP, W / 2, 1360 - abs(math.sin(t * 6)) * 18, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь маме,", "у которой в чате класса", "300 непрочитанных"], t, WAVE, size=74); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/pc_scenes", seed=641, frames=fr, tail=1.1)
