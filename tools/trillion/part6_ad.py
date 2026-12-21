"""Ч.6 «$1 трлн»: 2D-реклама Exclusive Apps (сцена 4) кадрами f%05d.jpg. Usage: part4_ad.py frames_dir"""
import sys, math, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw
from reel_kit_ep1 import F, ease, pop, paste_c
from character_v2 import character
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cues.json")))["cues"]
A = (C[3][1] + C[4][0]) / 2; B = (C[4][1] + C[5][0]) / 2; out = sys.argv[1]; os.makedirs(out, exist_ok=True)
PH = character("happy", "phone"); WV = character("happy", "wave")
Y = (255, 196, 40); Y2 = (255, 214, 90); DK = (20, 24, 42); GR = (111, 220, 90)
def bg(t):
    im = Image.new("RGBA", (1080, 1920), Y); d = ImageDraw.Draw(im); cx, cy = 540, 1250
    for k in range(18):
        a = k / 18 * 2 * math.pi + t * .25; b = a + math.pi / 18
        d.polygon([(cx, cy), (cx + 3000 * math.cos(a), cy + 3000 * math.sin(a)), (cx + 3000 * math.cos(b), cy + 3000 * math.sin(b))], fill=Y2)
    return im
def frame(u):
    im = bg(u); d = ImageDraw.Draw(im)
    k = ease(u / .5); y0 = int(120 - (1 - k) * 300)
    d.rounded_rectangle([70, y0, 1010, y0 + 560], 44, fill=DK)
    d.text((540, y0 + 80), "Exclusive Apps", font=F("Black", 84), fill=(242, 182, 50), anchor="mm")
    for j, l in enumerate(["Приложение по вашему ТЗ", "для бизнеса, школы —", "и даже для целой планеты"]):
        if u > .4 + j * .25: d.text((540, y0 + 200 + j * 68), l, font=F("SemiBold", 52), fill=(255, 255, 255), anchor="mm")
    if u > 1.4:
        s = pop((u - 1.4) / .4); w = int(600 * s)
        if w > 10:
            d.rounded_rectangle([540 - w // 2, y0 + 400, 540 + w // 2, y0 + 490], 45, fill=(242, 182, 50))
            if s > .8: d.text((540, y0 + 445), "Пишите в директ!", font=F("Black", 44), fill=DK, anchor="mm")
    px, py = 640, 800; ph = Image.new("RGBA", (380, 700), (0, 0, 0, 0)); q = ImageDraw.Draw(ph)
    q.rounded_rectangle([0, 0, 379, 699], 50, fill=(18, 18, 22)); q.rounded_rectangle([12, 12, 367, 687], 40, fill=(248, 248, 250))
    q.text((40, 60), "Новое ТЗ", font=F("Black", 40), fill=DK)
    q.rounded_rectangle([30, 130, 350, 360], 26, fill=(46, 94, 220)); q.ellipse([50, 150, 130, 230], fill=GR)
    q.ellipse([70, 175, 86, 200], fill=DK); q.ellipse([94, 175, 110, 200], fill=DK)
    q.text((145, 160), "От: Король", font=F("Bold", 25), fill="white"); q.text((145, 200), "планета 1000", font=F("Medium", 24), fill=(220, 230, 255))
    q.text((55, 260), "Приложение для", font=F("Medium", 26), fill=(220, 230, 255)); q.text((55, 300), "всей планеты", font=F("Bold", 32), fill="white")
    q.text((40, 400), "Жителей: 1000  ✓", font=F("Bold", 30), fill=DK); q.text((40, 450), "Предоплата 50% ✓", font=F("Bold", 30), fill=DK)
    ok = u > 3.2; q.rounded_rectangle([30, 560, 350, 650], 30, fill=(51, 209, 122) if ok else (242, 182, 50))
    q.text((190, 605), "Принято ✓" if ok else "Принять", font=F("Black", 36), fill=DK, anchor="mm")
    k2 = ease((u - .3) / .6); im.paste(ph, (px, int(py + (1 - k2) * 900)), ph)
    ch = WV if int(u * 3) % 2 and u > 3.5 else PH
    paste_c(im, ch, 330, 1380 + int(math.sin(u * 5) * 8), scale=1.0)
    d = ImageDraw.Draw(im); d.text((540, 1830), "+998 90 970 06 03 · @exclusive_apps.uz", font=F("Bold", 38), fill=DK, anchor="mm")
    return im
n0 = math.ceil(A * 30); n1 = int(B * 30)
for k in range(n0, n1 + 1):
    t = k / 30
    if t < A or t >= B: continue
    frame(t - A).convert("RGB").save(f"{out}/f{k:05d}.jpg", quality=92)
print("ad", n0, n1)
