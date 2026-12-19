"""r1 19.12 (12:40): «31 декабря: 40 записей — а мастеров 4?!» — до/после, идея приложения для салона красоты, ~21 с.
Очередь клиенток, 4 зеркала → тетрадка: две записи на 14:00, ждут 60 мин, телефон звонит → приложение: мастер + свободное
время → занятое серое, напоминание за 2 часа, Click → CTA «Отправь подруге, у которой салон красоты».
Usage: reel_salon.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_gap import lady, COLS as LCOLS, HAIR
from reel_santa import snow
sys.argv = _a
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("a1", "31 декабря: в салоне 40 записей — а мастеров всего 4?!", "O"),
        ("a2", "Две записи на одно время, клиентки ждут час, а телефон не замолкает.", "L"),
        ("a3", "А если приложение для салона? Клиентка сама выбирает мастера и свободное время.", "O"),
        ("a4", "Занятое время уже не выбрать. За 2 часа — напоминание, оплата через Click.", "L"),
        ("a5", "Отправь подруге, у которой салон красоты!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_PNK = radial((20, 8, 16), (170, 50, 120), cy=0.45, r=1050).convert("RGBA")
G_RED = radial((22, 8, 8), (170, 40, 40), cy=0.42, r=1000).convert("RGBA")
G_VIO = radial((12, 8, 26), (100, 60, 210), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone"); HAP = character("happy", "up")
LADY = {m: [lady(LCOLS[i % 5], HAIR[(i * 2) % 5], m, 180) for i in range(8)] for m in ("wow", "smile", "sad")}
MASTERS = [("Нигора", PINK), ("Лола", (150, 110, 255)), ("Сабина", ORG), ("Мадина", BLU)]


def mirror(s=1.0, busy=True, i=0):
    im = Image.new("RGBA", (220, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 0, 200, 230], 90, fill=(250, 220, 150)); d.rounded_rectangle([34, 14, 186, 216], 76, fill=(190, 225, 245))
    d.line([70, 50, 110, 30], fill=WHITE, width=8); d.rounded_rectangle([50, 250, 170, 300], 20, fill=(60, 40, 60)); d.rectangle([104, 300, 116, 330], fill=(60, 40, 60))
    if busy: im.alpha_composite(lady(LCOLS[(i + 2) % 5], HAIR[i % 5], "smile", 120), (50, 120))
    return im.resize((int(220 * s), int(330 * s)), Image.LANCZOS)


def counter(n, label="записей", col=RED):
    im = Image.new("RGBA", (300, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 299, 229], 50, fill=col); center(d, 150, 95, str(n), F("Black", 120), WHITE); center(d, 150, 188, label, F("Bold", 38), WHITE)
    return im


def notebook(k):
    im = Image.new("RGBA", (860, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 639], 30, fill=(252, 248, 232))
    for y in range(110, 640, 82): d.line([30, y, 830, y], fill=(190, 205, 230), width=3)
    d.line([150, 0, 150, 640], fill=(240, 150, 150), width=4)
    d.text((40, 28), "31 декабря · записи", font=F("Black", 46), fill=INK)
    rows = [("13:00", "Шахноза — маникюр", INK), ("14:00", "Малика — укладка", RED), ("14:00", "Дилноза — укладка", RED), ("15:00", "Зарина — ???", INK), ("15:00", "Севара — ???", RED)]
    for i, (tm, nm, col) in enumerate(rows):
        if k < i * .12: break
        y = 124 + i * 82; d.text((24, y + 4), tm, font=F("Bold", 36), fill=col); d.text((172, y), nm, font=F("SemiBold", 42), fill=col)
    if k > .45: d.rounded_rectangle([20, 284, 840, 376], 20, outline=RED, width=8)
    return im


def ring_icon(t, s=180):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=GRN); a = math.sin(t * 30) * 12
    ph = Image.new("RGBA", (s, s), (0, 0, 0, 0)); p = ImageDraw.Draw(ph)
    p.rounded_rectangle([s * .3, s * .22, s * .7, s * .78], 18, fill=WHITE); p.rectangle([s * .38, s * .3, s * .62, s * .64], fill=GRN)
    im.alpha_composite(ph.rotate(a, resample=Image.BICUBIC)); return im


def app(k, step):
    im, d = phone_frame("Салон «Нигора»", "31 декабря · запись", accent=PINK)
    d.text((54, 222), "Мастер", font=F("Bold", 32), fill=GREY)
    for i, (nm, col) in enumerate(MASTERS):
        x = 54 + i * 132; sel = step >= 1 and i == 0
        d.ellipse([x, 268, x + 108, 376], fill=col, outline=INK if sel else None, width=6); center(d, x + 54, 322, nm[0], F("Black", 50), WHITE)
        center(d, x + 54, 404, nm, F("SemiBold", 24), INK)
    d.text((54, 450), "Свободное время", font=F("Bold", 32), fill=GREY)
    times = ["10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00", "18:00"]
    busy = {1, 3, 4, 6}
    for j, tm in enumerate(times):
        x, y = 54 + (j % 3) * 172, 500 + (j // 3) * 96
        b = j in busy and step >= 2; sel = j == 5 and step >= 1 and k > .55
        fill = (225, 225, 232) if b else (PINK if sel else WHITE)
        d.rounded_rectangle([x, y, x + 156, y + 78], 22, fill=fill, outline=(220, 220, 228), width=2)
        center(d, x + 78, y + 39, tm, F("Bold", 34), (170, 170, 178) if b else (WHITE if sel else INK))
        if b: d.line([x + 20, y + 39, x + 136, y + 39], fill=(170, 170, 178), width=4)
    if step >= 1 and k > .7:
        d.rounded_rectangle([54, 820, 566, 920], 30, fill=PINK); center(d, 310, 870, "Записаться · 15:00", F("Black", 38), WHITE)
    if step >= 2:
        d.rounded_rectangle([54, 950, 566, 1040], 30, fill=(0, 170, 240)); center(d, 310, 995, "Оплачено · Click ✓", F("Black", 36), WHITE)
    return im


def s1(t, T):
    c = snow(G_PNK.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["31 декабря: 40 записей", "а мастеров 4?!"], F("Black", 68), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 270, pop((t + .12) / .28))
    n = int(8 + min(1, t / (T * .6)) * 32)
    z = max(0, min(1, (1.3 - t) / .3))
    for i in range(4): paste_c(c, mirror(0.9, True, i), 165 + i * 250, 700, 1, min(1, max(0, (t - .3 - i * .1) / .2)))
    for i in range(5): paste_c(c, LADY["wow"][i], 120 + i * 210, 1430 + math.sin(t * 6 + i) * 8, 0.9, min(1, max(0, (t - .6 - i * .1) / .2)))
    paste_c(c, counter(n), 880, 1080, pop((t - .4) / .2))
    paste_c(c, SHK, W / 2 - 230 * (1 - z), 1060 - 30 * (1 - z) + math.sin(t * 10) * 6, 0.34 + .40 * z)
    return c


def s2(t, T):
    c = G_RED.copy(); k = t / T
    paste_c(c, pill(["Хаос до обеда"], F("Black", 84), WHITE, (24, 24, 32, 255)), W / 2, 240, pop(t / .2))
    paste_c(c, notebook(k), W / 2, 700, pop(t / .25))
    if k > .35: paste_c(c, counter(60, "мин ждут", ORG), 230, 1220, pop((k - .35) / .08))
    if k > .6: paste_c(c, ring_icon(t), 560, 1220, pop((k - .6) / .08))
    for i in range(2): paste_c(c, LADY["sad"][i + 3], 680 + i * 170, 1460, 0.8)
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 230, 1500, 0.3)
    return c


def s3(t, T):
    c = G_VIO.copy(); k = t / T
    paste_c(c, pill(["Записывается сама"], F("Black", 80), WHITE, PINK + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, app(k, 1), 630, 1000, 0.84, min(1, t / .3)); paste_c(c, PH, 170, 1340, 0.3)
    return c


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Без двойных записей"], F("Black", 76), WHITE, GRN + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, app(1, 2), 330, 1030, 0.7)
    if k > .3: paste_c(c, notif("Нигора, 15:00 — ждём вас!", "Через 2 часа · напоминание", "!", PINK, w=900), W / 2, 420, pop((k - .3) / .08), 1)
    if k > .45:
        for i in range(2): paste_c(c, LADY["smile"][i + 1], 790 + (i - .5) * 200, 1120, 0.95, min(1, (k - .45) / .1))
    paste_c(c, HAP, 800, 1430 - abs(math.sin(t * 6)) * 18, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь подруге,", "у которой", "салон красоты"], t, WAVE, size=78); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/salon_scenes", seed=653, frames=fr, tail=1.1)
