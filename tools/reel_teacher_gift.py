"""r2 26.12 (20:10, кандидат 10K): «Подарок учителю: 30 учеников — а сдали 18?!» — ~15 с, зацикливание.
30 → 18 крупно с первого кадра → чат «я скинула / а кому? / наличкой Малике» (87 сообщений) → Малика: «А я думала, это на торт!»
→ приложение: кто сдал, напоминание, отчёт → 30/30, и последний кадр = первый кадр. Дикторы: Dmitry (Озод), Svetlana (мама), Elena (Малика).
voice_dir: g1 g2a g2b g2c g3 g4 g5 .wav (после voice_prep). Usage: reel_teacher_gift.py voice_dir out.mp4 [--frames sheet.jpg] [--cover cover.jpg]"""
import math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reel_speko_kit as rsk
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
DK = (24, 24, 32); SKIN = (240, 198, 164)
SHK = character("shock", "up"); HAP = character("happy", "up"); SPH = character("shock", "phone")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_CHT = radial((10, 12, 30), (70, 70, 190), cy=0.42, r=1050).convert("RGBA")
G_PNK = radial((34, 8, 26), (220, 60, 120), cy=0.5, r=1050).convert("RGBA")
G_BLU = radial((8, 12, 26), (50, 90, 210), cy=0.42, r=1050).convert("RGBA")
G_GRN = radial((6, 20, 14), (26, 140, 84), cy=0.42, r=1100).convert("RGBA")
money = lambda v: f"{int(round(v / 10000) * 10000):,}".replace(",", " ")
ease01 = lambda x: (lambda v: v * v * (3 - 2 * v))(max(0, min(1, x)))


def render(fn, dur, path, fade=0):
    """Без затемнения на стыках: первый и последний кадр должны совпасть (зацикливание)"""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(int(round(dur * 30))): p.stdin.write(fn(i / 30, dur).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0


_sub = rsk.subtitle
rsk.subtitle = lambda c, txt, t, col=YEL: _sub(c, txt, t, y=1560, col=col)
rsk.render = render; rsk.build_dialog.__defaults__ = (0.1, 0.2, 0.9)


def woman(mood="talk", hair=(58, 34, 26), dress=(150, 90, 230), mouth=True, extra=None):
    """Мама, 560x900 (как character_v2): длинные волосы, серьги; mood talk|oops; mouth — рот открыт"""
    im = Image.new("RGBA", (1120, 1800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda *a: [v * 2 for v in a]
    d.rounded_rectangle(R(116, 90, 444, 600), 300, fill=hair)
    d.rounded_rectangle(R(126, 500, 434, 896), 150, fill=dress)
    d.rounded_rectangle(R(240, 420, 320, 540), 60, fill=(222, 172, 136)); d.polygon(R(214, 498, 346, 498, 280, 590), fill=(222, 172, 136))
    d.ellipse(R(152, 150, 408, 470), fill=SKIN)
    d.pieslice(R(134, 96, 426, 420), 180, 360, fill=hair); d.pieslice(R(150, 190, 410, 330), 180, 300, fill=SKIN)
    d.polygon(R(134, 250, 172, 250, 160, 470, 130, 500), fill=hair); d.polygon(R(426, 250, 388, 250, 400, 470, 430, 500), fill=hair)
    for x in (224, 336):
        r = 27 if mood == "oops" else 21
        d.ellipse(R(x - 24, 308 - r, x + 24, 308 + r), fill=WHITE); d.ellipse(R(x - 13, 296, x + 13, 322), fill=(66, 40, 28)); d.ellipse(R(x + 1, 299, x + 8, 306), fill=WHITE)
        d.arc(R(x - 27, 300 - r, x + 27, 336), 200, 340, fill=INK, width=10)
        by = 246 if mood == "oops" else 258
        d.arc(R(x - 30, by, x + 30, by + 40), 205, 335, fill=hair, width=13)
        d.ellipse(R(x - 34 + (-14 if x < 280 else 14), 346, x + 34 + (-14 if x < 280 else 14), 380), fill=(246, 164, 150))
    d.arc(R(268, 330, 292, 356), 20, 160, fill=(206, 150, 116), width=7)
    if mouth: d.ellipse(R(252, 382, 308, 432 if mood == "talk" else 440), fill=(140, 34, 44)); d.ellipse(R(264, 410, 296, 430), fill=(236, 120, 120))
    else: d.arc(R(248, 376, 312, 416), 20, 160, fill=(190, 50, 70), width=13)
    for x in (146, 414): d.ellipse(R(x - 9, 400, x + 9, 422), fill=(255, 210, 90))
    if extra: extra(d, R)
    return im.resize((560, 900), Image.LANCZOS)


def _phone(d, R):
    d.line(R(150, 600, 120, 760, 230, 700), fill=(130, 74, 206), width=100, joint="curve"); d.rounded_rectangle(R(214, 600, 300, 752), 24, fill=INK)
    d.rounded_rectangle(R(222, 610, 292, 742), 14, fill=(130, 196, 255)); d.ellipse(R(206, 680, 262, 736), fill=SKIN)


def _cash(d, R):
    for i in range(4):
        y = 720 - i * 20
        d.rounded_rectangle(R(160, y, 400, y + 74), 18, fill=(96, 180, 120), outline=(50, 120, 76), width=6)
    d.ellipse(R(252, 672, 308, 722), fill=(200, 236, 206)); d.ellipse(R(128, 676, 196, 740), fill=SKIN); d.ellipse(R(364, 676, 432, 740), fill=SKIN)


MOM = {m: woman("talk", mouth=m, extra=_phone) for m in (True, False)}
MAL = {m: woman("oops", hair=(30, 22, 26), dress=(20, 150, 150), mouth=m, extra=_cash) for m in (True, False)}


def cake(s=1.0):
    im = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([10, 340, 410, 410], fill=(230, 230, 240))
    for (x0, y0, x1, y1, col) in [(50, 220, 370, 376, (255, 190, 206)), (100, 120, 320, 236, (255, 236, 214))]:
        d.rounded_rectangle([x0, y0, x1, y1], 26, fill=col)
        d.rounded_rectangle([x0, y0, x1, y0 + 34], 17, fill=(150, 50, 80))
        for i, x in enumerate(range(x0 + 6, x1 - 34, 44)): d.rounded_rectangle([x, y0 + 14, x + 30, y0 + 52 + (i % 3) * 14], 15, fill=(150, 50, 80))
    for x, cc in [(160, BLU), (210, ORG), (260, GRN)]:
        d.rounded_rectangle([x - 7, 62, x + 7, 124], 5, fill=cc); d.ellipse([x - 10, 30, x + 10, 64], fill=(255, 214, 80))
    return im


def arrow(col=WHITE, w=150):
    im = Image.new("RGBA", (w, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 44, w - 50, 76], 14, fill=col); d.polygon([(w - 66, 4), (w - 2, 60), (w - 66, 116)], fill=col); return im


CAKE = cake(); KD = [kid(COL, "smile", s=86) for COL in (BLU, ORG, PINK, GRN, (150, 90, 230))]; KC = [kid((120, 120, 132), "cry", s=86) for _ in range(1)]
PAID = set(random.Random(5).sample(range(30), 18))


def big(c, a, b, colb, lab, sh=0, sb=1.0):
    """Две цифры крупно: 30 → 18"""
    paste_c(c, pill([str(a)], F("Black", 300), WHITE, (0, 0, 0, 0)), 262, 540)
    paste_c(c, arrow(), 541, 540, .72)
    paste_c(c, pill([str(b)], F("Black", 300), colb, (0, 0, 0, 0)), 822 + sh, 540, sb)
    d = ImageDraw.Draw(c)
    for x, w, tx, fg, bg in [(262, 340, "учеников", INK, WHITE), (822, 300, lab, WHITE, RED if b < 30 else (30, 150, 80))]:
        d.rounded_rectangle([x - w / 2, 696, x + w / 2, 782], 34, fill=bg + (255,)); center(d, x, 739, tx, F("Black", 54), fg)


def bar(c, y, k, txt):
    d = ImageDraw.Draw(c); d.rounded_rectangle([90, y, 990, y + 74], 37, fill=(0, 0, 0, 255)); d.rounded_rectangle([98, y + 8, 98 + max(60, 884 * k), y + 66], 29, fill=GRN)
    center(d, W / 2, y + 37, txt, F("Black", 40), WHITE)


def s1(t, T):
    c = G_RED.copy(); sh = math.sin(t * 42) * 12 * max(0, 1 - t / .7)
    z = 1 - ease01((t - 1.25) / .3)   # первая секунда — герой крупно
    paste_c(c, pill(["Подарок учителю"], F("Black", 76), INK, YEL + (255,)), W / 2, 270)
    big(c, 30, 18, YEL, "сдали?!", sh, 1 + .07 * abs(math.sin(t * 6)) * (t > .02))
    if z < 1:
        for i in range(30):
            q = (t - 1.3 - i * .018) / .12
            if q > 0:
                x, y = 100 + (i % 10) * 98, 876 + (i // 10) * 122; ok = i in PAID
                paste_c(c, KD[i % 5] if ok else KC[0], x, y, pop(q), 1 if ok else .75)
        if t > 1.7:
            k = ease01((t - 1.7) / .6) * .6; bar(c, 1204, k, f"{money(1500000 * k)} из 1 500 000 сум")
    paste_c(c, SHK, W / 2, 1450 - 210 * z + math.sin(t * 12) * 6, 0.36 + .56 * z)
    return c


# ---- сцена 2: чат -----
_a, _b, _c = [len(rsk.read(f"{VD}/{n}.wav")) / rsk.SR for n in ("g2a", "g2b", "g2c")]; GP = .1
CH = [(0, "Дилноза", "Я скинула!", PINK), (_a + GP, "Озод", "А кому??", BLU), (_a + _b + 2 * GP, "Дилноза", "Наличкой отдала… Малике", PINK),
      (_a + _b + .75, "Сардор", "А сколько скидываемся?", ORG), (_a + _b + 1.05, "Камола", "Я ещё в ноябре сдала!", (150, 90, 230)),
      (_a + _b + 1.35, "Жасур", "А что дарим?", GRN), (_a + _b + 1.6, "Нигора", "Кто вообще собирает?!", RED)]


def s2(t, T):
    c = G_CHT.copy(); n = sum(t >= a for a, *_ in CH)
    lay = Image.new("RGBA", (960, 640), (0, 0, 0, 0))
    last = CH[n - 1][0]; off = max(0, n - 4) * 156 - (156 * (1 - ease01((t - last) / .12)) if n > 4 else 0)
    for i, (a, nm, s, col) in enumerate(CH[:n]):
        y = 78 + i * 156 - off
        if -70 < y < 720: paste_c(lay, msg(nm, s, col, w=920), 480, y, pop((t - a) / .15 + .3) if i == n - 1 else 1) if 72 <= y <= 566 else lay.alpha_composite(msg(nm, s, col, w=920).crop((0, max(0, 70 - int(y)), 920, 140)), (20, max(0, int(y) - 70)))
    c.alpha_composite(lay, (60, 400))
    d = ImageDraw.Draw(c); d.rounded_rectangle([60, 230, 1020, 370], 40, fill=DK + (255,))
    d.ellipse([86, 250, 186, 350], fill=PINK); center(d, 136, 300, "5А", F("Black", 42), WHITE)
    d.text((212, 252), "Родители 5«А»", font=F("Black", 46), fill=WHITE); d.text((212, 312), "подарок учителю", font=F("SemiBold", 34), fill=(180, 180, 200))
    cnt = int(1 + 86 * min(1, t / (T - .35)) ** 1.6)
    paste_c(c, pill([str(cnt)], F("Black", 72), WHITE, RED + (255,), pad=(30, 18), radius=54), 925, 300, 1 + .1 * abs(math.sin(t * 14)))
    ta = t < _a or t > _a + _b + 1.5 * GP
    paste_c(c, MOM[ta and t < T - .1 and talking(t, 9)], 300, 1330 - (abs(math.sin(t * 9)) * 14 if ta else 0), .62)
    paste_c(c, SPH, 780, 1330 - (0 if ta else 24), .62 if ta else .68)
    return c


def s3(t, T):
    c = G_PNK.copy(); k = t / T; z = 1 + .05 * k
    paste_c(c, pill(["Малика:", "«Я думала,", "это на ТОРТ!»"], F("Black", 92), WHITE, DK + (255,), colors=[(255, 170, 200), WHITE, YEL]), W / 2, 420, .6 + .4 * pop(t / .2))
    paste_c(c, MAL[t < T - .15 and talking(t, 8)], 390, 1120 + math.sin(t * 9) * 5, .95 * z)
    if k > .42: paste_c(c, CAKE, 810, 1130, 1.05 * pop((k - .42) / .1))
    paste_c(c, pill(["600 000 сум"], F("Black", 58), INK, (170, 240, 184, 255)), 390, 1440, pop(t / .2))
    if k > .55: paste_c(c, pill(["?!"], F("Black", 150), RED, (0, 0, 0, 0)), 900, 800, pop((k - .55) / .1))
    return c


ROW = [("Дилноза", "наличные · отметила Малика", -1), ("Нигора", "Payme", -1), ("Сардор", "Click", .34), ("Камола", "Payme", .46)]


def app(k):
    im, d = phone_frame("Подарок учителю", "5«А» · видно всем родителям", accent=PUR)
    p = ease01((k - .3) / .4); n = 18 + int(round(12 * p))
    d.rounded_rectangle([40, 222, 580, 462], 34, fill=(30, 150, 80) if n == 30 else PUR)
    center(d, 310, 296, f"{n} из 30", F("Black", 96), WHITE); center(d, 310, 376, f"{money(n * 50000)} сум", F("Bold", 42), YEL)
    d.rounded_rectangle([70, 416, 550, 438], 11, fill=(255, 255, 255, 90) if False else (90, 60, 200) if n < 30 else (20, 110, 60)); d.rounded_rectangle([70, 416, 70 + 480 * n / 30, 438], 11, fill=WHITE)
    for i, (nm, via, a) in enumerate(ROW):
        y = 484 + i * 106; ok = k > a; d.rounded_rectangle([40, y, 580, y + 94], 26, fill=(228, 248, 234) if ok else (255, 236, 236))
        d.ellipse([58, y + 20, 112, y + 74], fill=GRN if ok else RED); center(d, 85, y + 47, "✓" if ok else "!", F("Black", 34), WHITE)
        d.text((132, y + 10), nm, font=F("Bold", 36), fill=INK); d.text((132, y + 54), via if ok else "ещё не сдали · напомнили", font=F("SemiBold", 27), fill=(40, 140, 80) if ok else RED)
    if k > .66:
        d.rounded_rectangle([40, 918, 580, 1130], 30, fill=(255, 246, 214)); d.text((66, 932), "Куда ушли деньги", font=F("Black", 36), fill=INK)
        for j, (l, v) in enumerate([("Сертификат", "1 200 000"), ("Букет", "300 000")]):
            if k > .7 + j * .07:
                y = 990 + j * 62; d.text((66, y), l, font=F("SemiBold", 34), fill=INK); f = F("Black", 34); d.text((554 - text_size(d, v, f)[0], y), v, font=f, fill=(30, 130, 70))
    return im


def s4(t, T):
    c = G_BLU.copy(); k = t / T
    paste_c(c, pill(["Всё видно ВСЕМ"], F("Black", 88), INK, YEL + (255,)), W / 2, 270, .6 + .4 * pop(t / .2))
    paste_c(c, app(k), W / 2, 985, .92)
    paste_c(c, pill(["Идея приложения · сделаем по вашему ТЗ"], F("Bold", 38), WHITE, PUR + (255,), pad=(28, 16)), W / 2, 385, 1, min(1, t / .3))
    return c


_r = random.Random(26); CF = [(_r.random() * W, _r.random() * 1500, _r.uniform(200, 520), _r.choice([YEL, PINK, BLU, ORG, WHITE]), _r.uniform(9, 17), _r.random() * 6) for _ in range(90)]


def s5(t, T):
    """30 из 30 → CTA → цифра откатывается к 18: последний кадр = первый кадр s1"""
    m = ease01((t - (T - .75)) / .6); c = Image.blend(G_GRN, G_RED, m)
    if m < 1:
        o = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for x, y, v, col, r, ph in CF:
            yy = (y + v * t) % 1600; xx = x + math.sin(t * 3 + ph) * 26; d.rounded_rectangle([xx - r, yy - r * abs(math.cos(t * 6 + ph)) - 2, xx + r, yy + r * abs(math.cos(t * 6 + ph)) + 2], 4, fill=col + (int(230 * (1 - m)),))
        c.alpha_composite(o)
    n = 30 - int(round(12 * m)); s = .92
    paste_c(c, pill(["Подарок учителю"], F("Black", 76), INK, YEL + (255,)), W / 2, 270)
    big(c, 30, n, YEL, "сдали ✓" if n == 30 else "сдали?!", 0, 1 + (.05 * max(0, 1 - t / .3) if t < .3 else 0))
    paste_c(c, HAP if m < .35 else SHK, W / 2, 1240 - abs(math.sin(t * 7)) * 22 * (1 - m), s)
    if t > .85 and m < .5:
        a = pop((t - .85) / .2) * (1 - m * 2)
        paste_c(c, pill(["Отправь в родительский чат"], F("Black", 62), INK, WHITE + (255,)), W / 2, 1330, a)
        paste_c(c, pill(["Своё приложение? +998 90 970 06 03"], F("Bold", 40), WHITE, PUR + (255,), pad=(28, 16)), W / 2, 1440, a)
    return c


def cover():
    c = G_RED.copy(); paste_c(c, pill(["Подарок учителю"], F("Black", 84), INK, YEL + (255,)), W / 2, 390)
    lay = Image.new("RGBA", c.size, (0, 0, 0, 0)); big(lay, 30, 18, YEL, "сдали?!"); c.alpha_composite(lay, (0, 120)); paste_c(c, SHK, W / 2, 1390, .98)
    paste_c(c, pill(["Где деньги?!"], F("Black", 76), INK, WHITE + (255,)), W / 2, 1560); return c


if __name__ == "__main__":
    if "--cover" in sys.argv: cover().convert("RGB").save(sys.argv[sys.argv.index("--cover") + 1], quality=92); sys.exit()
    z = np.zeros(int(GP * rsk.SR), np.float32); r = lambda n: rsk.read(f"{VD}/{n}.wav")
    lvl = lambda a: a * (.1 / max(1e-4, float(np.sqrt((a[np.abs(a) > .01] ** 2).mean()))))   # голоса на одной громкости
    def save(n, a):
        with wave.open(f"{VD}/{n}_f.wav", "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rsk.SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
    save("g2", np.concatenate([lvl(r("g2a")), z, lvl(r("g2b")), z, lvl(r("g2c"))]))
    for n in ("g1", "g3", "g4", "g5"): save(n, lvl(r(n)))
    SUBS = [("g1", "", "O"), ("g2", "", "L"), ("g3", "", "L"), ("g4", "А в приложении видно всем: кто сдал, кто нет и куда ушли деньги!", "O"), ("g5", "", "O")]
    SC = [s1, s2, s3, s4, s5]; LN = [(f"{VD}/{n}_f.wav", s, w) for n, s, w in SUBS]
    if "--frames" in sys.argv:
        v, cu = rsk.build_dialog(LN, tail=1.15); D = len(v) / rsk.SR; bs = rsk.bounds(cu, D); sh = Image.new("RGB", (360 * 5, 640 * 4))
        for i, (a, b) in enumerate(bs):
            for j, q in enumerate((0, .35, .65, .999)):
                sh.paste(SC[i](q * (b - a), b - a).convert("RGB").resize((360, 640)), (i * 360, j * 640))
        sh.save(sys.argv[sys.argv.index("--frames") + 1]); print("dur", D, bs); sys.exit()
    make_reel(LN, SC, OUT, os.environ.get("WD", "/tmp/teacher_scenes"), seed=787, tail=1.15)
