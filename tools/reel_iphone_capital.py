"""r2 30.11 (20:10, главный): мини-квиз + витрина My Capital «Купил iPhone в рассрочку за 15 млн. Через год он стоит…?»
А) 12 млн Б) 10 млн В) 8 млн → «примерно 8, почти половина испарилась» → в My Capital: iPhone ▼, золото ▲, всё на одном
экране в сумах, ИИ-советчик. Аудитория: студенты/молодёжь Ташкента (рассрочка). Повод переслать: «Отправь другу, который
берёт iPhone в рассрочку». Usage: reel_iphone_capital.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Купил iPhone в рассрочку за 15 миллионов. А через год он стоит… сколько?!", "O"),
        ("Угадай: двенадцать, десять или восемь миллионов?", "L"),
        ("Примерно восемь. Почти половина денег — испарилась!", "L"),
        ("Все вещи и деньги — на одном экране, в сумах. И ИИ подскажет, что выгоднее.", "L"),
        ("Отправь другу, который берёт iPhone в рассрочку!", "O")]
FILES = ["c1", "c2", "c3", "c5", "c6"]
LINES = [(f"{VD}/{f}.wav", s, w) for f, (s, w) in zip(FILES, SUBS)]
DARK = rk.DARK
GLOW = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
BLUE = radial((10, 10, 16), (20, 70, 140), cy=0.42, r=1000).convert("RGBA")
GRN = (52, 199, 89); RED = (230, 60, 70); GOLD = (230, 190, 40); YEL = (255, 236, 160)
SH = character("shock", "phone"); UP = character("happy", "up"); WAVE = character("happy", "wave")

def iphone(price, col=(20, 20, 24)):  # смартфон с ценником
    im = Image.new("RGBA", (420, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 0, 360, 560], 56, fill=(30, 30, 36))
    d.rounded_rectangle([74, 14, 346, 546], 46, fill=(70, 90, 170))
    d.rounded_rectangle([90, 30, 200, 160], 30, fill=(40, 40, 46))
    for cx, cy in [(120, 62), (168, 62), (120, 118)]: d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(15, 15, 18), outline=(90, 90, 100), width=4)
    d.rounded_rectangle([0, 590, 419, 699], 36, fill=(255, 255, 255))
    f = F("Black", 64); tw, th, oy = text_size(d, price, f); d.text((210 - tw / 2, 644 - th / 2 - oy), price, font=f, fill=col)
    return im
PH15 = iphone("15 млн"); PH8 = iphone("8 млн", RED)

def option(letter, s, hl=None):
    bgc = (255, 255, 255, 245) if hl is None else ((52, 199, 89, 255) if hl else (90, 90, 100, 200))
    return pill([f"{letter})  {s}"], F("Black", 64), (20, 20, 24) if hl is None else (255, 255, 255), bgc, pad=(44, 22))

def s1(t, T):  # крючок
    c = DARK.copy()
    sh = math.sin(t * 40) * 9 if t < .8 else 0
    paste_c(c, pill(["iPhone за 15 млн.", "Через год — ?!"], F("Black", 96), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 340, pop(t / .3))
    paste_c(c, pill(["в рассрочку"], F("Black", 52), (20, 20, 24), YEL + (255,)), W / 2, 560, pop((t - .4) / .3) if t > .4 else 0)
    paste_c(c, PH15, 780, 1060 + math.sin(t * 3) * 8, 0.9)
    paste_c(c, SH, 300, 1170 + math.sin(t * 10) * 5, 0.62)
    return c

def s2(t, T):  # квиз
    c = BLUE.copy()
    paste_c(c, pill(["Угадай цену через год"], F("Black", 66), (255, 255, 255), PUR + (255,)), W / 2, 260, pop(t / .3))
    for i, (l, s) in enumerate([("А", "12 млн"), ("Б", "10 млн"), ("В", "8 млн")]):
        k = (t - .3 - i * T * .18) / .3
        if k > 0: paste_c(c, option(l, s), W / 2, 470 + i * 160, pop(k))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1240, 0.55)
    return c

def s3(t, T):  # ответ
    c = DARK.copy()
    for i, (l, s) in enumerate([("А", "12 млн"), ("Б", "10 млн"), ("В", "8 млн")]):
        paste_c(c, option(l, s, hl=(i == 2)), W / 2, 260 + i * 150, 0.85)
    paste_c(c, PH8, 330, 1040 + math.sin(t * 3) * 6, 0.8)
    paste_c(c, pill(["−47%"], F("Black", 130), (255, 255, 255), RED + (255,), pad=(40, 20)), 780, 900, pop((t - .3) / .3) if t > .3 else 0)
    if t > T * .45: paste_c(c, pill(["испарилось", "7 млн сум"], F("Black", 54), (20, 20, 24), YEL + (255,)), 780, 1130, pop((t - T * .45) / .3))
    return c

ASSETS = [("iPhone 15", "8 млн сум", "−47% ▼", RED), ("Золото · 10 г", "12 млн сум", "+14% ▲", GRN),
          ("$ 500 на карте", "6,3 млн сум", "+3% ▲", GRN), ("Ноутбук", "5 млн сум", "−30% ▼", RED)]

def cap_phone(k):
    im, d = phone_frame("My Capital", "моё · в сумах")
    for i, (a, v, ch, col) in enumerate(ASSETS):
        if k > i * .16:
            card(d, 40, 220 + i * 150, 540, 128, a, v, col)
            f = F("Black", 30); tw, th, oy = text_size(d, ch, f); d.text((556 - tw, 220 + i * 150 + 72), ch, font=f, fill=col)
    if k > .7:
        d.rounded_rectangle([40, 840, 580, 1100], 28, fill=(20, 20, 24))
        d.rounded_rectangle([70, 868, 160, 912], 18, fill=PUR); d.text((88, 870), "ИИ", font=F("Black", 32), fill=(255, 255, 255))
        d.text((178, 872), "советчик", font=F("SemiBold", 28), fill=(170, 170, 180))
        d.text((70, 940), "Техника дешевеет.", font=F("Black", 40), fill=(255, 255, 255))
        d.text((70, 995), "Копи на то, что растёт.", font=F("Bold", 34), fill=(120, 230, 140))
    return im

def s4(t, T):  # витрина
    c = GLOW.copy()
    paste_c(c, pill(["My Capital · один экран"], F("Black", 60), (255, 255, 255), GRN + (255,)), W / 2, 200, pop(t / .3))
    paste_c(c, cap_phone(t / (T * .8)), 620, 880, 0.95)
    paste_c(c, UP, 170, 1260, 0.4)
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "который берёт iPhone", "в рассрочку"], F("Black", 80), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 980, 0.55)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1330, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03"], F("SemiBold", 38), (200, 200, 215), (0, 0, 0, 0)), W / 2, 1430, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/iph_scenes", seed=293, frames=fr, tail=1.4)
