"""r2 02.01.2027 (20:10): «Новый год на даче: нас 8 — а скинулись 5?!». Шаблон двух цифр (раз в неделю; прошлый 26.12) +
детектив с поворотом (третий должник — сам Озод) + идея приложения «кто скинул». Зацикливание: последний кадр = первый (8 — 5).
Голоса: Dmitry (k1, k2, k4, k6; atempo 1.3), ноутбук cartesia Alexei (k3, k5; 1.25).
Usage: reel_skinulis.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
from reel_neighbor import plov

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("k1", "Новый год на даче. Нас восемь. А скинулись — пятеро!", "O"),
        ("k2", "Сардор: «завтра скину». Жасур: «я же уголь купил». А третий молчит.", "O"),
        ("k3", "Проверяю чат. Третий, кто не скинул… это ты, Озод.", "L"),
        ("k4", "Я?! Да я же всю ночь плов варил!", "O"),
        ("k5", "Хорошо. Плов засчитан. Ставлю галочку.", "L"),
        ("k6", "Отправь в чат, где кто-то до сих пор не скинул.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_NOIR = radial((10, 10, 16), (80, 60, 120), cy=0.45, r=1000).convert("RGBA")
G_GRN = radial((6, 20, 12), (40, 170, 90), cy=0.42, r=1100).convert("RGBA")
G_GOLD = radial((24, 18, 6), (200, 150, 30), cy=0.42, r=1100).convert("RGBA")
SHK = character("shock", "up"); HAP = character("happy", "wave"); NEU = character("neutral", "down")
COLS = [BLU, GRN, ORG, PINK, (150, 90, 255), (0, 190, 200), (230, 80, 60), (120, 160, 60)]
NAMES = ["Бек", "Сардор", "Тимур", "Жасур", "Азиз", "Озод", "Рустам", "Умид"]
PAID = [True, False, True, False, True, False, True, True]


def mark(ok, s=70):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=GRN if ok else RED)
    center(d, s / 2, s / 2, "✓" if ok else "?", F("Black", int(s * .6)), WHITE); return im


def grid(c, t, y0=820, osod_ok=False):
    for i in range(8):
        x = 170 + (i % 4) * 247; y = y0 + (i // 4) * 330
        if t > i * .06:
            paste_c(c, kid(COLS[i], "smile" if PAID[i] or (i == 5 and osod_ok) else "sad", 170), x, y, pop((t - i * .06) / .25))
            ok = PAID[i] or (i == 5 and osod_ok)
            if t > .5: paste_c(c, mark(ok), x + 70, y - 100, pop((t - .5 - i * .03) / .2))


def big_title(c, t):
    sh = math.sin(t * 40) * 8 if t < .6 else 0
    paste_c(c, pill(["НАС 8 —", "СКИНУЛИСЬ 5?!"], F("Black", 96), WHITE, (140, 20, 40, 255), colors=[WHITE, YEL]), W / 2 + sh, 360, pop((t + .15) / .28))


def s1(t, T):
    c = G_RED.copy(); big_title(c, t); grid(c, t + .6)
    return c


def s2(t, T):
    c = G_NOIR.copy()
    paste_c(c, pill(["ОТГОВОРКИ"], F("Black", 86), WHITE, (60, 40, 120, 255)), W / 2, 290, pop((t + .12) / .28))
    ms = [msg("Сардор", "завтра скину!", BLU), msg("Жасур", "я же уголь купил!", ORG), msg("???", "…", GREY)]
    for i, m in enumerate(ms):
        tt = t - i * T / 3.2
        if tt > 0: paste_c(c, m, W / 2, 560 + i * 190, pop(tt / .25))
    paste_c(c, NEU, W / 2, 1330, .45)
    return c


def chat_phone(t, reveal=False, fixed=False):
    im, d = phone_frame("Дача · НГ", "кто скинул", 620, 1100, PUR)
    for i in range(8):
        y = 220 + i * 100; ok = PAID[i] or (i == 5 and fixed)
        hl = i == 5 and reveal
        if hl: d.rounded_rectangle([24, y - 10, 596, y + 80], 20, fill=(255, 230, 230) if not fixed else (225, 250, 230))
        d.ellipse([44, y, 114, y + 70], fill=COLS[i]); center(d, 79, y + 35, NAMES[i][0], F("Black", 34), WHITE)
        d.text((136, y + 12), NAMES[i] if (i != 5 or reveal) else "???", font=F("Bold", 38), fill=INK)
        if i == 5 and fixed: d.text((330, y + 18), "плов", font=F("SemiBold", 32), fill=GREY)
        d.ellipse([520, y + 10, 570, y + 60], fill=GRN if ok else RED); center(d, 545, y + 35, "✓" if ok else "✗", F("Black", 30), WHITE)
    return im


def s3(t, T):
    c = G_NOIR.copy(); rev = t > T * .6
    paste_c(c, pill(["ПРОВЕРЯЮ ЧАТ…" if not rev else "ЭТО ТЫ, ОЗОД"], F("Black", 80), WHITE, (RED if rev else (60, 40, 120)) + (255,)), W / 2, 290, pop((t + .12) / .28))
    paste_c(c, chat_phone(t, reveal=rev), 380, 1010, .78)
    paste_c(c, LAP[("smug" if rev else "neutral", talking(t) and t < T - .3)], 860, 1250, .3)
    return c


def s4(t, T):
    c = G_GOLD.copy(); sh = math.sin(t * 40) * 8 if t < .6 else 0
    paste_c(c, pill(["«Я?! Я ЖЕ", "ПЛОВ ВАРИЛ!»"], F("Black", 84), WHITE, (160, 90, 10, 255), colors=[WHITE, YEL]), W / 2 + sh, 320, pop((t + .12) / .28))
    paste_c(c, SHK, 380, 1050, .75); paste_c(c, plov(1.1), 800, 1250, pop(t / .3))
    return c


def s5(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["ПЛОВ ЗАСЧИТАН ✓"], F("Black", 80), WHITE, (20, 120, 60, 255)), W / 2, 290, pop((t + .12) / .28))
    paste_c(c, chat_phone(t, reveal=True, fixed=t > T * .45), 380, 1010, .78)
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], 860, 1250, .3)
    return c


def s6(t, T):
    c = G_RED.copy()
    if t < T - .8:
        paste_c(c, pill(["Отправь в чат, где кто-то", "до сих пор не скинул"], F("Black", 58), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 330, pop(t / .3))
        paste_c(c, HAP, 330, 1000, .55); paste_c(c, plov(.9), 780, 1050)
        paste_c(c, pill(["Идея приложения: кто скинул —", "галочка, остальным напоминание"], F("Bold", 40), INK, (255, 255, 255, 240)), W / 2, 1300, pop((t - .3) / .3))
        if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ", "+998 90 970 06 03"], F("Bold", 40), WHITE, (20, 20, 24, 230), colors=[WHITE, YEL]), W / 2, 1450, pop((t - .5) / .3))
    else:  # зацикливание: возвращаемся к первому кадру
        big_title(c, 1.0); grid(c, 2.0)
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/skin_scenes", seed=1013, frames=fr, tail=1.6)
