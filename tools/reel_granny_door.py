"""r2 27.12 (20:10): «Кто встретит бабушку 31-го?» — и весь семейный чат замолчал. Семейный юмор + групповой чат (как хит «Буду!»),
без шаблона двух цифр. Отговорки (дядя на работе, у тёти холодец, брат поставил лайк) → поворот: бабушка сама приехала и стоит у двери →
«а стол не накрыли!» → идея приложения для семьи: каждое дело с именем, «Встретить бабушку — Озод ✓» → «Отправь в семейный чат, где все молчат».
Голоса: Dmitry (Озод b1,b2 atempo 1.3, b4 1.2), ноутбук cartesia Alexei (b3 1.25, b5 1.3). voice_dir: b1..b5.wav.
Usage: reel_granny_door.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
from reel_granny_call import granny
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
SUBS = [("b1", "В семейном чате спросили: кто встретит бабушку 31-го? И все… замолчали.", "O"),
        ("b2", "Дядя: «я на работе». Тётя: «у меня холодец». А брат просто поставил лайк.", "O"),
        ("b3", "А бабушка уже написала: «Я сама приехала. Стою у двери. Почему никто не открывает?»", "L"),
        ("b4", "Бабушка?! Сама?! А мы даже стол не накрыли!", "O"),
        ("b5", "В приложении для семьи каждое дело с именем. Встретить бабушку — Озод. Галочка. Никто не молчит.", "L")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_BLU = radial((6, 10, 26), (40, 90, 200), cy=0.42, r=1100).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_WIN = radial((8, 10, 22), (70, 90, 150), cy=0.45, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); NEU = character("neutral", "phone"); WAVE = character("happy", "wave")


def chat_phone(t, stage):
    """Семейный чат. stage 0: вопрос мамы + тишина; 1: отговорки; 2: сообщение бабушки"""
    pw, ph = 860, 1080
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], 70, fill=(18, 18, 22)); d.rounded_rectangle([16, 16, pw - 17, ph - 17], 58, fill=(222, 232, 242))
    d.rounded_rectangle([16, 16, pw - 17, 150], 58, fill=(60, 120, 200)); d.rectangle([16, 100, pw - 17, 150], fill=(60, 120, 200))
    d.text((60, 50), "Семья", font=F("Black", 46), fill=WHITE); d.text((60, 104), "14 участников", font=F("SemiBold", 26), fill=(210, 225, 255))
    rows = [("Мама", "Кто встретит бабушку 31-го?", PINK)]
    if stage >= 1:
        rows += [("Дядя", "я на работе", BLU), ("Тётя", "у меня холодец", ORG), ("Брат", "поставил лайк", GRN)]
        n = 1 + min(3, int(t / .9) + 1)
        rows = rows[:n]
    if stage >= 2: rows = [("Мама", "Кто встретит бабушку 31-го?", PINK), ("Брат", "поставил лайк", GRN), ("Бабушка", "Я сама приехала. Стою у двери", RED)]
    for i, (nm, tx, col) in enumerate(rows):
        im.alpha_composite(msg(nm, tx, col, w=780), (40, 190 + i * 165))
    if stage == 0:
        center(d, pw / 2, 520, "Прочитали все…", F("Bold", 40), (120, 130, 150))
        center(d, pw / 2, 580, "ответов: нет", F("Bold", 40), (200, 60, 60))
    return im


def door(t):
    im = Image.new("RGBA", (560, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 560, 900], fill=(110, 70, 45)); d.rectangle([30, 30, 530, 900], fill=(150, 95, 60))
    for y in (80, 480): d.rounded_rectangle([80, y, 480, y + 340], 20, outline=(120, 75, 45), width=10)
    d.ellipse([440, 460, 480, 500], fill=(230, 200, 90)); d.rectangle([230, 120, 330, 160], fill=(230, 200, 90))
    center(d, 280, 140, "45", F("Black", 34), (110, 70, 45))
    return im


def suitcase():
    im = Image.new("RGBA", (220, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([70, 0, 150, 50], 14, outline=(60, 60, 70), width=12)
    d.rounded_rectangle([0, 40, 220, 250], 26, fill=(200, 60, 80)); d.line([0, 140, 220, 140], fill=(160, 40, 60), width=8)
    return im


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def s1(t, T):  # крючок: чат молчит
    c = G_BLU.copy(); title(c, ["ВЕСЬ ЧАТ", "МОЛЧИТ…"], t, RED, 290, 100)
    paste_c(c, chat_phone(t, 0), W / 2, 1040, .82)
    paste_c(c, SHK, 880, 1400, .32)
    return c


def s2(t, T):  # отговорки
    c = G_BLU.copy(); title(c, ["Отговорки"], t, (60, 60, 80), 280, 84)
    paste_c(c, chat_phone(t, 1), W / 2, 1040, .82)
    return c


def s3(t, T):  # поворот: бабушка у двери
    c = G_WIN.copy(); title(c, ["А бабушка…", "уже у двери!"], t, RED, 300, 86)
    paste_c(c, door(t), 300, 1130, .9)
    paste_c(c, granny("wait", .78, phone=True), 760, 1150, 1)
    paste_c(c, suitcase(), 900, 1400, .8)
    if t > T * .5:
        paste_c(c, pill(["тук-тук!"], F("Black", 60), INK, YEL + (255,)), 340, 640 + math.sin(t * 20) * 6, pop((t - T * .5) / .2))
    return c


def table_empty():
    im = Image.new("RGBA", (760, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 60, 760, 120], 20, fill=(180, 120, 80)); d.rectangle([60, 120, 100, 300], fill=(140, 90, 60)); d.rectangle([660, 120, 700, 300], fill=(140, 90, 60))
    center(d, 380, 30, "пусто", F("Black", 50), (255, 200, 200))
    return im


def s4(t, T):  # паника
    c = G_RED.copy(); title(c, ["Бабушка?!", "САМА?!"], t, (120, 20, 30), 300, 110)
    sh = math.sin(t * 50) * 12 if t < 1 else 0
    paste_c(c, table_empty(), W / 2, 1470, .9)
    paste_c(c, SHK, W / 2 + sh, 980, .58)
    return c


def fam_phone(t):
    im, d = phone_frame("Семья · 31 декабря", "кто что делает", 620, 1060)
    rows = [("14:00", "Встретить бабушку — Озод", GRN), ("15:00", "Холодец — тётя", ORG), ("17:00", "Стол — дядя", BLU), ("18:00", "Хлеб — брат", PINK)]
    for i, (a, b, col) in enumerate(rows):
        if t > i * .55: card(d, 34, 230 + i * 150, 552, 130, a + "  ✓", b, col)
    return im


def s5(t, T):  # приложение для семьи + финал
    c = G_GRN.copy(); title(c, ["Никто не молчит"], t, (30, 110, 70), 270, 80)
    paste_c(c, fam_phone(t), 360, 900, .82)
    paste_c(c, granny("happy", .5, phone=False), 850, 900, 1); paste_c(c, WAVE, 850, 1290, .34)
    if t > T * .55:
        paste_c(c, pill(["Отправь в семейный чат,", "где все молчат"], F("Bold", 44), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 1490, pop((t - T * .55) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/granny_scenes", seed=823, frames=fr, tail=1.2)
