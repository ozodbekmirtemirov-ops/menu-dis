"""22.12: «21 000 просмотров за месяц — а было 20?!» — рилс-благодарность (Озодбек просил), ~17 с, голос Speko Dmitry.
Usage: reel_20k.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("k1", "21 000 просмотров за месяц — а в начале было всего 20?!", "O"),
        ("k2", "Наши первые рилсы смотрели 20 человек. Мама, папа и пара друзей.", "O"),
        ("k3", "А потом вы начали пересылать: барбер, Тайный Санта, офис…", "O"),
        ("k4", "И за 30 дней — 21 000! Спасибо вам!", "O"),
        ("k5", "Следующая цель — 50 000. Отправь этот рилс другу!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G1 = radial((24, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G2 = radial((8, 10, 22), (40, 70, 150), cy=0.45, r=1000).convert("RGBA")
G3 = radial((14, 8, 26), (110, 60, 200), cy=0.42, r=1000).convert("RGBA")
G4 = radial((20, 12, 6), (190, 110, 30), cy=0.42, r=1050).convert("RGBA")
SHK = character("shock", "up"); UP = character("happy", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
random.seed(21); CONF = [(random.randint(0, W), random.randint(-H, 0), random.choice([YEL, PINK, BLU, GRN, PUR]), random.uniform(.6, 1.4), random.randint(10, 22)) for _ in range(110)]


def confetti(c, t):
    d = ImageDraw.Draw(c)
    for x, y, col, sp, s in CONF:
        yy = (y + t * 700 * sp) % (H + 200) - 100; xx = x + math.sin(t * 3 + x) * 30
        d.rounded_rectangle([xx, yy, xx + s * 1.6, yy + s], 4, fill=col)


def views_badge(n, col=WHITE, bg=INK, size=120):
    return pill([f"▶ {n:,}".replace(",", " ")], F("Black", size), col, bg + (255,))


def s1(t, T):
    c = G1.copy(); sh = math.sin(t * 40) * 10 if t < .8 else 0
    paste_c(c, pill(["21 000 просмотров —", "а было 20?!"], F("Black", 66), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 250, pop((t + .12) / .28))
    k = min(1, max(0, (t - .2) / (T * .7))); n = int(20 + (21000 - 20) * (k ** 2.2))
    paste_c(c, views_badge(n, YEL, (30, 20, 24)), W / 2, 560, pop((t - .1) / .2))
    paste_c(c, pill(["20"], F("Black", 80), WHITE, (60, 60, 70, 255)), 250, 760, pop((t - .3) / .2))
    paste_c(c, pill(["→"], F("Black", 80), WHITE, (0, 0, 0, 0)), 420, 760, pop((t - .4) / .2))
    paste_c(c, pill(["21 000"], F("Black", 80), INK, YEL + (255,)), 690, 760, pop((t - .5) / .2))
    z = max(0, min(1, (1.3 - t) / .3))
    paste_c(c, SHK, W / 2 + 280 * (1 - z), 1340 - 100 * z + math.sin(t * 10) * 6, 0.42 + .35 * z)
    return c


def s2(t, T):
    c = G2.copy(); k = t / T
    paste_c(c, pill(["Месяц назад"], F("Black", 74), WHITE, (0, 0, 0, 0)), W / 2, 220, pop(t / .25))
    im, d = phone_frame("Наш первый рилс", "24 ноября", accent=BLU)
    d.rounded_rectangle([40, 230, 580, 760], 30, fill=(230, 232, 240)); center(d, 310, 495, "▶", F("Black", 140), (180, 184, 200))
    d.text((60, 800), "▶ 20 просмотров", font=F("Black", 48), fill=INK)
    paste_c(c, im, W / 2, 820, 0.66, min(1, t / .3))
    who = [("Мама", PINK), ("Папа", BLU), ("Друзья", GRN)]
    for i, (nm, col) in enumerate(who):
        a = .25 + i * .15
        if k > a:
            x = 220 + i * 320; paste_c(c, kid(col, s=150), x, 1300, pop((k - a) / .08))
            paste_c(c, pill([nm], F("Bold", 40), INK, WHITE + (255,)), x, 1440, pop((k - a) / .08))
    return c


HITS = [("«Буду» 10 — пришли 7", 1389, BLU), ("Тайный Санта", 1276, PINK), ("Офис: 6 из 20", 1267, GRN), ("Барбер", 1193, ORG)]


def s3(t, T):
    c = G3.copy(); k = t / T
    paste_c(c, pill(["Вы начали", "пересылать →"], F("Black", 72), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 230, pop(t / .25))
    for i, (nm, v, col) in enumerate(HITS):
        a = .05 + i * .17
        if k < a: continue
        im = Image.new("RGBA", (900, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 899, 189], 40, fill=WHITE); d.rounded_rectangle([24, 24, 166, 166], 30, fill=col)
        center(d, 95, 95, "▶", F("Black", 70), WHITE)
        d.text((196, 30), nm, font=F("Black", 50), fill=INK); d.text((196, 104), f"▶ {v:,}".replace(",", " ") + " просмотров", font=F("Bold", 40), fill=col)
        paste_c(c, im, W / 2 + (1 - ease((k - a) / .1)) * 500, 500 + i * 230, 0.95)
    paste_c(c, PH, 200, 1400 + math.sin(t * 6) * 5, 0.32)
    return c


def bars(k):
    im = Image.new("RGBA", (900, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    vals = [25, 60, 150, 250, 520, 900, 1300]
    for i, v in enumerate(vals):
        h = 500 * v / 1300 * min(1, max(0, k * 1.6 - i * .1)); x = 20 + i * 125
        d.rounded_rectangle([x, 540 - h, x + 95, 540], 18, fill=YEL if i == 6 else WHITE)
    return im


def s4(t, T):
    c = G4.copy(); confetti(c, t); k = t / T
    paste_c(c, pill(["21 000"], F("Black", 220), YEL, (0, 0, 0, 0)), W / 2, 330, pop(t / .3))
    paste_c(c, pill(["просмотров за 30 дней"], F("Black", 60), WHITE, (0, 0, 0, 0)), W / 2, 510, pop((t - .15) / .25))
    paste_c(c, bars(k), W / 2, 890)
    if k > .45: paste_c(c, pill(["Спасибо вам! ❤"], F("Black", 70), INK, WHITE + (255,), colors=[RED]), W / 2, 1290, pop((k - .45) / .1))
    paste_c(c, UP, 830, 1420 - abs(math.sin(t * 6)) * 25, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); confetti(c, t * .5)
    cta(c, ["Следующая цель —", "50 000!"], t, WAVE, tag="Отправь этот рилс другу →", size=86); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/k20_scenes", seed=721, frames=fr, tail=1.1)
