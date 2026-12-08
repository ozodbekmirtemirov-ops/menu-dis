"""r1 08.12 (12:40): «Бабушка: „Внучок, а ты кем работаешь?!“» (POV-сценка, диалог с ноутбуком), ~22 с.
Крючок: лицо героя в шоке + сообщение бабушки → «делаю приложения» — «это как Телеграм?» → ноутбук объясняет на примере
записи в поликлинику (час звонков → 1 клик) → бабушка хвастается соседкам → «Отправь другу, который не может объяснить бабушке, кем работает».
Usage: reel_babushka.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("b1", "Бабушка спросила: «Внучок, а ты кем работаешь?!»", "O"),
        ("b2", "Делаю приложения! А она: «Это как Телеграм?» Ну… почти.", "O"),
        ("b3", "Бабушка, помните, вы час дозванивались в поликлинику? В приложении — запись в один клик.", "L"),
        ("b4", "Теперь она всем соседкам рассказывает: мой внук делает приложения!", "O"),
        ("b5", "Отправь другу, который не может объяснить бабушке, кем работает!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); ORG = (255, 159, 10); RED = (220, 50, 50); PINK = (255, 120, 150); BLU = (60, 150, 255)
G_PINK = radial((16, 8, 12), (170, 50, 100), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((6, 8, 16), (30, 70, 150), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (20, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); NEU = character("neutral", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")

def msg(text, who="Бабушка", t_str="12:05", letter="Б", col=PINK, w=880):
    f = F("Bold", 44); im = Image.new("RGBA", (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 199], 40, fill=(255, 255, 255, 250))
    d.ellipse([26, 44, 138, 156], fill=col)
    tw, th, oy = text_size(d, letter, F("Black", 56)); d.text((82 - tw / 2, 100 - th / 2 - oy), letter, font=F("Black", 56), fill=(255, 255, 255))
    d.text((164, 34), f"{who} · {t_str}", font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((164, 86), text, font=f, fill=(20, 20, 24))
    return im

def clinic_phone(k):
    im, d = phone_frame("Поликлиника", "запись к врачу")
    slots = [("Терапевт", "Пн 10:00"), ("Окулист", "Пн 11:30"), ("Кардиолог", "Вт 09:00")]
    for i, (doc, tm) in enumerate(slots):
        card(d, 44, 230 + i * 165, 532, 140, tm, ("✓ " if k > .7 and i == 0 else "") + doc, col=GRN if (k > .7 and i == 0) else BLU)
    if k > .35:
        d.rounded_rectangle([44, 760, 576, 880], 40, fill=GRN if k > .7 else PUR)
        t = "Вы записаны ✓" if k > .7 else "Записаться"
        tw, th, oy = text_size(d, t, F("Black", 46)); d.text((310 - tw / 2, 820 - th / 2 - oy), t, font=F("Black", 46), fill=(255, 255, 255))
    return im

def ring(t):
    im = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([50, 50, 250, 250], fill=(230, 60, 70))
    d.arc([95, 95, 205, 205], 200, 340, fill=(255, 255, 255), width=26)
    d.rounded_rectangle([88, 150, 128, 190], 12, fill=(255, 255, 255)); d.rounded_rectangle([172, 150, 212, 190], 12, fill=(255, 255, 255))
    for j in range(3):
        r = 110 + ((t * 120 + j * 40) % 120)
        d.ellipse([150 - r, 150 - r, 150 + r, 150 + r], outline=(230, 60, 70, max(0, 200 - int(r))), width=6)
    return im

def s1(t, T):  # крючок
    c = G_PINK.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Бабушка: «А ты кем", "работаешь?!»"], F("Black", 70), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 300, pop(t / .28))
    if t > .3: paste_c(c, msg("Внучок, кем ты работаешь?"), W / 2, 570, 1, min(1, (t - .3) / .2))
    paste_c(c, SH, W / 2, 1150 + math.sin(t * 10) * 6, 0.62)
    return c

def s2(t, T):  # «как Телеграм?»
    c = G_BLU.copy(); k = t / T
    paste_c(c, pill(["Делаю приложения!"], F("Black", 72), (20, 20, 24), YEL + (255,)), W / 2, 280, pop(t / .25))
    if k > .3: paste_c(c, msg("Это как Телеграм?", t_str="12:06"), W / 2, 520, 1, min(1, (k - .3) / .1))
    if k > .7: paste_c(c, pill(["Ну… почти"], F("Black", 60), (255, 255, 255), PUR + (255,)), W / 2, 760, pop((k - .7) / .1))
    paste_c(c, NEU, W / 2, 1180 + math.sin(t * 3) * 4, 0.6)
    return c

def s3(t, T):  # ноутбук: поликлиника
    c = DARK.copy(); k = t / T
    if k < .4:
        paste_c(c, pill(["1 час дозвона", "в поликлинику"], F("Black", 70), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2, 300, pop(t / .25))
        paste_c(c, ring(t), W / 2, 760, 1.2)
        paste_c(c, pill(["Занято… занято… занято…"], F("Bold", 48), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1010)
    else:
        kk = (k - .4) / .6
        paste_c(c, pill(["В приложении —", "1 клик"], F("Black", 66), (20, 20, 24), YEL + (255,), colors=[(20, 20, 24), GRN]), W / 2, 250, pop(kk / .12))
        paste_c(c, clinic_phone(kk), 380, 930, 0.8, min(1, kk / .12))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 850, 1290, 0.4)
    return c

def s4(t, T):  # бабушка хвастается
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Чат «Соседки»"], F("Black", 62), (255, 255, 255), (0, 0, 0, 0)), W / 2, 230, pop(t / .25))
    paste_c(c, msg("Мой внук делает приложения!", t_str="12:30", w=960), W / 2, 420, 1, min(1, t / .3))
    for i, (who, txt, l, col) in enumerate([("Гульнора", "Ого! Молодец!", "Г", ORG), ("Дилором", "А моему внуку можно?", "Д", BLU)]):
        if k > .3 + i * .2: paste_c(c, msg(txt, who, "12:31", l, col, w=860), W / 2 + 40, 650 + i * 230, 1, min(1, (k - .3 - i * .2) / .1))
    paste_c(c, HAP, W / 2, 1300, 0.42)
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "который не может", "объяснить бабушке,", "кем работает"], F("Black", 68), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), (255, 255, 255), YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1020, 0.5)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/babushka_scenes", seed=443, frames=fr, tail=1.3)
