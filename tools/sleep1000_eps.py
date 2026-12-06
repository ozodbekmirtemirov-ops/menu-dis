"""Сериал «Вклад на 1000 лет» — серии S1E2, S1E3, S2E1, S2E2, S2E3 (сделаны 06.12, выход 07–11.12 в 19:00).
Usage: sleep1000_eps.py <ep> <voice_dir> <out.mp4> [sheet.jpg]; ep = s1e2|s1e3|s2e1|s2e2|s2e3."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sleep1000_kit import *

# ---------------- новые фоны и персонажи ----------------
def lab2026():
    im = vgrad((226, 238, 250), (190, 210, 232)).convert("RGBA"); d = ImageDraw.Draw(im)
    for x in (60, 400, 740):
        d.rounded_rectangle([x, 260, x + 280, 470], 20, fill=(30, 50, 80))
        for k in range(4): d.line([(x + 30, 300 + k * 40), (x + 30 + 60 + (k * 53) % 180, 300 + k * 40)], fill=(80, 220, 255), width=10)
    d.rectangle([0, 1200, W, H], fill=(170, 188, 210))
    return im

def tashkent2026():
    im = vgrad((120, 190, 255), (220, 240, 255)).convert("RGBA"); d = ImageDraw.Draw(im)
    for x, w_, h_, col in [(0, 200, 600, (90, 120, 170)), (180, 160, 760, (70, 100, 150)), (620, 220, 680, (80, 110, 160)), (860, 220, 820, (60, 90, 140))]:
        d.rectangle([x, 1300 - h_, x + w_, 1350], fill=col)
        for yy in range(1340 - h_, 1320, 60):
            for xx in range(x + 20, x + w_ - 20, 50): d.rectangle([xx, yy, xx + 24, yy + 30], fill=(190, 220, 255))
    tx = 470; d.polygon([(tx, 1350), (tx + 40, 380), (tx + 80, 1350)], fill=(200, 205, 215))
    d.ellipse([tx - 20, 520, tx + 100, 600], fill=(220, 60, 60)); d.line([(tx + 40, 380), (tx + 40, 260)], fill=(200, 205, 215), width=8)
    d.rectangle([0, 1350, W, H], fill=(70, 74, 84))
    for x in range(0, W, 140): d.rectangle([x, 1560, x + 70, 1574], fill=(240, 240, 240))
    return im

def bank2026():
    im = vgrad((236, 242, 250), (206, 216, 232)).convert("RGBA"); d = ImageDraw.Draw(im)
    for x in range(0, W, 270): d.rectangle([x + 10, 160, x + 250, 1100], fill=(200, 225, 245), outline=(170, 190, 210), width=6)
    d.rounded_rectangle([340, 200, 740, 300], 20, fill=(20, 90, 200)); d.text((390, 222), "BANK 2026", font=F("Black", 54), fill=(255, 255, 255))
    d.rectangle([0, 1150, W, H], fill=(180, 190, 205))
    return im

def future3026():
    im = vgrad((40, 20, 90), (240, 110, 200)).convert("RGBA"); d = ImageDraw.Draw(im)
    rnd = random.Random(3)
    for _ in range(60):
        x, y = rnd.randint(0, W), rnd.randint(0, 700); d.ellipse([x, y, x + 4, y + 4], fill=(255, 255, 255))
    for cx, cy, s in [(250, 900, 1.0), (820, 760, 0.8), (560, 1180, 1.2)]:
        d.ellipse([cx - 220 * s, cy - 60 * s, cx + 220 * s, cy + 60 * s], fill=(255, 255, 255, 230))
        for k in range(3):
            bx = cx - 120 * s + k * 100 * s
            d.rounded_rectangle([bx, cy - (260 + k * 70) * s, bx + 70 * s, cy - 20 * s], 30, fill=(80, 230, 255) if k % 2 else (170, 120, 255))
    d.rectangle([0, 1500, W, H], fill=(30, 16, 60))
    return im

def bank3026():
    im = radial((20, 10, 50), (90, 220, 255), cy=0.35, r=900).convert("RGBA"); d = ImageDraw.Draw(im)
    for r_ in range(300, 900, 120): d.ellipse([W / 2 - r_, 600 - r_ * 0.3, W / 2 + r_, 600 + r_ * 0.3], outline=(120, 240, 255), width=3)
    d.rounded_rectangle([300, 1230, 780, 1330], 30, fill=(255, 255, 255)); d.text((338, 1250), "ХРОН-БАНК 3026", font=F("Black", 48), fill=(60, 20, 120))
    d.rectangle([0, 1200, W, H], fill=(24, 14, 50))
    return im

def person(talk=False, hair=(40, 28, 20), suit=(40, 50, 70), coat=False, glasses=False):
    s = 2; im = Image.new("RGBA", (500 * s, 760 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = lambda v: v * s; cx = P(250)
    d.rounded_rectangle([cx - P(160), P(430), cx + P(160), P(760)], P(80), fill=(250, 250, 252) if coat else suit)
    d.polygon([(cx - P(40), P(440)), (cx + P(40), P(440)), (cx, P(560))], fill=(255, 255, 255))
    if not coat: d.polygon([(cx - P(12), P(450)), (cx + P(12), P(450)), (cx + P(8), P(580)), (cx - P(8), P(580))], fill=(200, 40, 60))
    d.ellipse([cx - P(110), P(170), cx + P(110), P(420)], fill=(232, 190, 150))
    d.chord([cx - P(115), P(140), cx + P(115), P(330)], 180, 360, fill=hair)
    for sx in (-1, 1):
        d.ellipse([cx + sx * P(45) - P(12), P(270), cx + sx * P(45) + P(12), P(296)], fill=(40, 30, 26))
        if glasses: d.ellipse([cx + sx * P(45) - P(34), P(250), cx + sx * P(45) + P(34), P(316)], outline=(30, 30, 30), width=P(6))
    if talk: d.ellipse([cx - P(24), P(340), cx + P(24), P(380)], fill=(140, 50, 50))
    else: d.arc([cx - P(30), P(320), cx + P(30), P(370)], 20, 160, fill=(140, 50, 50), width=P(7))
    return im.resize((500, 760), Image.LANCZOS)

def robot(talk=False):
    s = 2; im = Image.new("RGBA", (500 * s, 760 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = lambda v: v * s; cx = P(250)
    d.rounded_rectangle([cx - P(150), P(420), cx + P(150), P(740)], P(70), fill=(240, 244, 252))
    d.ellipse([cx - P(40), P(520), cx + P(40), P(600)], fill=(80, 230, 255))
    d.rounded_rectangle([cx - P(150), P(130), cx + P(150), P(400)], P(80), fill=(240, 244, 252))
    d.rounded_rectangle([cx - P(120), P(170), cx + P(120), P(360)], P(60), fill=(20, 24, 50))
    for sx in (-1, 1): d.rounded_rectangle([cx + sx * P(50) - P(18), P(220), cx + sx * P(50) + P(18), P(280)], P(14), fill=(80, 230, 255))
    if talk: d.rounded_rectangle([cx - P(40), P(300), cx + P(40), P(330)], P(10), fill=(80, 230, 255))
    else: d.line([(cx - P(40), P(315)), (cx + P(40), P(315))], fill=(80, 230, 255), width=P(8))
    d.line([(cx, P(130)), (cx, P(70))], fill=(200, 205, 220), width=P(8)); d.ellipse([cx - P(18), P(50), cx + P(18), P(86)], fill=(255, 90, 160))
    return im.resize((500, 760), Image.LANCZOS)

_P = {}
def cached(key, fn):
    if key not in _P: _P[key] = fn()
    return _P[key]
def sci(t): return cached(("sci", t), lambda: person(t, hair=(220, 220, 220), coat=True, glasses=True))
def clerk(t): return cached(("clerk", t), lambda: person(t, hair=(30, 20, 14), suit=(30, 60, 140)))
def rob(t): return cached(("rob", t), lambda: robot(t))

def phone_prop():
    im = Image.new("RGBA", (220, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 219, 399], 36, fill=(20, 20, 24)); d.rounded_rectangle([12, 12, 207, 387], 28, fill=(110, 70, 255))
    d.text((40, 160), "$", font=F("Black", 100), fill=(255, 255, 255)); return im

def car(col=(255, 80, 80), fly=False):
    im = Image.new("RGBA", (300, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 50, 290, 120], 30, fill=col); d.rounded_rectangle([70, 10, 230, 70], 26, fill=col)
    d.rounded_rectangle([90, 22, 210, 62], 14, fill=(200, 230, 255))
    if fly:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([40, 110, 260, 148], fill=(80, 230, 255, 200)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(6)))
    else:
        for x in (70, 230): d.ellipse([x - 26, 94, x + 26, 146], fill=(30, 30, 34))
    return im

def tea():
    im = Image.new("RGBA", (300, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([20, 200, 280, 250], fill=(240, 240, 240)); d.chord([50, 40, 250, 240], 0, 180, fill=(255, 255, 255)); d.rectangle([50, 120, 250, 140], fill=(255, 255, 255))
    d.ellipse([60, 110, 240, 150], fill=(170, 100, 40)); d.arc([220, 130, 290, 200], 270, 90, fill=(255, 255, 255), width=14)
    return im

def coin():
    im = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, 219, 219], fill=(80, 230, 255)); d.ellipse([18, 18, 201, 201], fill=(140, 100, 255))
    d.text((70, 56), "Х", font=F("Black", 100), fill=(255, 255, 255)); return im

# ---------------- общие сцены ----------------
def wake(bg_fn, year, helper):
    BG = bg_fn()
    def f(t, T, talk):
        c = BG.copy()
        inside = ch("sleepy" if t < 1.2 else "happy", "down").resize((240, 386), Image.LANCZOS).rotate(90, expand=True)
        paste_c(c, capsule(1.0, 1 - ease(t / 1.0), inside), W / 2, 1250, 1.15)
        badge(c, year, t, 280, (255, 214, 64), (20, 20, 24), 110)
        if helper: paste_c(c, helper(False), 230, 760, 0.6 * pop((t - 0.6) / 0.4))
        return c
    return f

def talk_scene(bg_fn, who_img, pills=(), oz="neutral", arms="down", oz_x=270, who_x=760):
    BG = bg_fn()
    def f(t, T, talk):
        c = BG.copy()
        if who_img: paste_c(c, who_img(talk and int(t * 7) % 2 == 0), who_x, 900, 0.95)
        paste_c(c, ch(oz, arms), oz_x, 1180, 0.85)
        for i, (txt, bg, fg, sz) in enumerate(pills):
            paste_c(c, pill([txt], F("Black", sz), fg, bg), W / 2, 250 + i * 140, pop((t - 0.2 - i * 0.8) / 0.4))
        return c
    return f

def oz_scene(bg_fn, mood, arms, title, tbg=(255, 214, 64), tfg=(20, 20, 24), extra=None, shake=False, tsz=80):
    BG = bg_fn()
    def f(t, T, talk):
        c = BG.copy()
        if extra: extra(c, t, T)
        sh = 8 * math.sin(t * 40) if shake and t < 0.6 else 0
        paste_c(c, ch(mood, arms), W / 2 + sh, 1130 + 8 * math.sin(t * 5), 1.15)
        if title: badge(c, title, t, 290, tbg, tfg, tsz)
        return c
    return f

def sleep_scene(bg_fn, y0, y1):
    BG = bg_fn()
    def f(t, T, talk):
        c = BG.copy()
        c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 20, int(110 * ease(t / T)))))
        inside = ch("sleepy", "down").resize((240, 386), Image.LANCZOS).rotate(90, expand=True)
        paste_c(c, capsule(0.9, ease((t - 0.2) / 1.2), inside), W / 2, 1100, 1.15)
        zzz(c, t, W / 2 + 160, 900)
        yr = int(y0 + (y1 - y0) * ease((t - 1.2) / max(0.5, T - 1.4)) ** 3)
        badge(c, f"{yr} год", 1, 280, (255, 255, 255), (20, 20, 24), 90, 0)
        return c
    return f

def walk_bank(bg_fn, label):
    BG = bg_fn()
    def f(t, T, talk):
        c = BG.copy(); d = ImageDraw.Draw(c)
        k = ease(t / T)
        d.rounded_rectangle([300 - 140 * k, 700, 780 + 140 * k, 1400], 30, fill=(30, 40, 70))
        d.rectangle([540 - 240 * k, 760, 540, 1400], fill=(150, 220, 255)); d.rectangle([540, 760, 540 + 240 * k, 1400], fill=(150, 220, 255))
        paste_c(c, pill([label], F("Black", 56), (255, 255, 255), (30, 60, 140)), W / 2, 620)
        paste_c(c, ch("happy", "down"), W / 2, 1300, 0.6 + 0.3 * k)
        return c
    return f

def next_scene(title, sub):
    return lambda t, T, talk: end_card(t, T, title, sub)
def ad(t, T, talk): return ad_card(t, T, talk)

# ---------------- серии ----------------
def ep_s1e2():
    def tour(c, t, T):
        x = -300 + (W + 600) * ((t * 0.35) % 1); paste_c(c, car((255, 80, 80)), x, 1480, 1.0)
        paste_c(c, car((60, 200, 120)), W - x, 1620, 0.9)
        paste_c(c, phone_prop(), 860, 760 + 20 * math.sin(t * 4), 0.9 * pop((t - 0.6) / 0.4))
    def apps(c, t, T):
        for i, s in enumerate(["Приложение для офиса", "Для школы", "Для магазина"]):
            paste_c(c, pill([s], F("Bold", 44), (20, 20, 24), (255, 255, 255)), W / 2, 480 + i * 110, pop((t - 0.3 - i * 0.3) / 0.4))
    return [
        ("N", "2026 год! Крышка капсулы открывается!", wake(lab2026, "2026 ГОД", sci)),
        ("O", "Где я?! Почему все смотрят в маленькие светящиеся коробочки?", oz_scene(lab2026, "shock", "up", "Что это?!", (255, 70, 70), (255, 255, 255), lambda c, t, T: paste_c(c, phone_prop(), 860, 760, 0.8), True)),
        ("B", "С возвращением! Вы проспали ровно 1000 лет. Добро пожаловать в 2026 год!", talk_scene(lab2026, sci, [("Добро пожаловать в 2026!", (80, 220, 255), (10, 30, 50), 60)], "happy")),
        ("N", "Озодбек отправляется на экскурсию по Ташкенту.", oz_scene(tashkent2026, "happy", "wave", "Экскурсия: Ташкент 2026", (255, 255, 255), (20, 20, 24), tour, tsz=60)),
        ("O", "Машины без лошадей! Еда приезжает сама! А в телефоне — целый банк!", oz_scene(tashkent2026, "happy", "up", "ВАУ!", (255, 214, 64), (20, 20, 24), tour, tsz=110)),
        ("N", "А ещё он узнаёт: теперь любое приложение можно заказать под себя!", oz_scene(tashkent2026, "happy", "phone", None, extra=apps)),
        ("O", "Стоп! А мой вклад? Там же проценты за 1000 лет!", oz_scene(tashkent2026, "shock", "up", "МОЙ ВКЛАД!", (255, 70, 70), (255, 255, 255), shake=True, tsz=100)),
        ("N", "Озодбек бежит в банк… Двери открываются…", walk_bank(tashkent2026, "BANK 2026")),
        ("N", "Сколько денег его там ждёт? Третья серия — завтра в 19:00!", next_scene("СЕРИЯ 3 — завтра в 19:00", "Сколько там денег?")),
        ("N", "Хотите своё приложение? Exclusive Apps сделает его под ваш заказ. Пришлите ТЗ!", ad),
    ]

def ep_s1e3():
    def calc(c, t, T):
        rows = ["$1 000", "× 1,0182 ^ 1000", "= $69 000 000 000"]
        for i, s in enumerate(rows):
            paste_c(c, pill([s], F("Black", 54), (20, 20, 24), (255, 255, 255) if i < 2 else (255, 214, 64)), W / 2, 260 + i * 130, pop((t - 0.3 - i * 0.9) / 0.4))
    def money_rain(c, t, T):
        for i in range(10):
            x = (i * 137) % W; y = ((t * 500 + i * 230) % 1800) - 200
            paste_c(c, money(1), x, y, 0.6)
    def cnt(c, t, T):
        calc(c, t, T)
    return [
        ("N", "Банк. Сердце Озодбека стучит как барабан!", walk_bank(bank2026, "BANK 2026")),
        ("O", "Здравствуйте! У меня вклад с 1026 года. 1000 долларов. Можно забрать?", talk_scene(bank2026, clerk, [("Вклад с 1026 года", (255, 214, 64), (20, 20, 24), 60)])),
        ("B", "Секундочку… 1000 долларов, 1,8%, 1000 лет… Ого!", talk_scene(bank2026, clerk, [("$1 000", (255, 255, 255), (20, 20, 24), 56), ("1,8% × 1000 лет", (255, 255, 255), (20, 20, 24), 56), ("= ОГО!", (255, 214, 64), (20, 20, 24), 72)], "neutral")),
        ("B", "Итого — 69 миллиардов долларов. Минус комиссия банка — 2 миллиарда.", talk_scene(bank2026, clerk, [("$69 000 000 000", (255, 255, 255), (20, 20, 24), 64), ("комиссия −$2 000 000 000", (255, 70, 70), (255, 255, 255), 50)], "shock")),
        ("O", "Комиссия — 2 миллиарда?! Ну ладно… А сколько тогда мне?", oz_scene(bank2026, "shock", "up", "КОМИССИЯ?!", (255, 70, 70), (255, 255, 255), shake=True, tsz=100)),
        ("B", "67 миллиардов долларов. Распишитесь вот здесь.", talk_scene(bank2026, clerk, [("ВАМ: $67 000 000 000", (120, 200, 110), (255, 255, 255), 62)], "happy", "up")),
        ("O", "67 миллиардов?! Знаете что? Кладу всё обратно — ещё на 1000 лет!", oz_scene(bank2026, "happy", "up", "$67 МЛРД!", (120, 200, 110), (255, 255, 255), money_rain, tsz=110)),
        ("N", "И Озодбек снова ложится в капсулу… до 3026 года!", sleep_scene(bank2026, 2026, 3026)),
        ("N", "Конец первого сезона! Второй сезон — завтра в 19:00!", next_scene("СЕЗОН 2 — завтра в 19:00", "Что будет в 3026 году?")),
        ("N", "А если вам нужно приложение — Exclusive Apps сделает его под ваш заказ. И ждать 1000 лет не придётся!", ad),
    ]

def ep_s2e1():
    def stack(c, t, T):
        for i in range(5): paste_c(c, money(3), 220 + i * 160, 700 - 10 * math.sin(t * 4 + i), 0.7 * pop((t - 0.2 - i * 0.1) / 0.4))
    def cap(c, t, T):
        paste_c(c, capsule(0.6 + 0.4 * math.sin(t * 5)), W / 2 + 120, 1420, 0.9)
    return [
        ("N", "Сезон второй! 2026 год. У Озодбека — 67 миллиардов долларов.", oz_scene(bank2026, "happy", "up", "СЕЗОН 2", (110, 70, 255), (255, 255, 255), stack, tsz=100)),
        ("O", "Решено! Снова кладу всё в банк. Ещё на 1000 лет!", talk_scene(bank2026, clerk, [("Вклад: $67 млрд", (120, 200, 110), (255, 255, 255), 60), ("Срок: 1000 лет", (255, 255, 255), (20, 20, 24), 56)], "happy", "up")),
        ("B", "Тогда вот вам капсула сна версии 2.0. С Wi-Fi и подогревом!", (lambda BG: (lambda t, T, talk: (lambda c: (paste_c(c, capsule(0.6 + 0.4 * math.sin(t * 5)), W / 2, 1300, 1.0 * pop(t / 0.5)), paste_c(c, clerk(talk and int(t * 7) % 2 == 0), 300, 780, 0.8), badge(c, "КАПСУЛА 2.0", t, 260, (80, 220, 255), (10, 30, 50), 80), badge(c, "Wi-Fi • подогрев", t, 400, (255, 255, 255), (20, 20, 24), 52, 0.6), c)[-1])(BG.copy())))(bank2026())),
        ("O", "Wi-Fi во сне?! Беру! Только разбудите меня в 3026-м.", oz_scene(bank2026, "happy", "wave", "Разбудите в 3026!", extra=cap, tsz=64)),
        ("B", "Будильник поставлен. Ваши деньги — в надёжных руках.", talk_scene(bank2026, clerk, [("⏰ 3026 год", (255, 255, 255), (20, 20, 24), 60)][0:0] + [("Будильник: 3026 год", (255, 255, 255), (20, 20, 24), 56)], "happy")),
        ("O", "Пока, 2026 год! Пока, плов! Увидимся через 1000 лет!", oz_scene(tashkent2026, "happy", "wave", "Пока, 2026!", tsz=90)),
        ("N", "Крышка закрывается… А 67 миллиардов ждут его в банке.", sleep_scene(bank2026, 2026, 3026)),
        ("N", "Что останется от его денег? Вторая серия — завтра в 19:00!", next_scene("СЕРИЯ 2 — завтра в 19:00", "Сезон 2: что останется от денег?")),
        ("N", "Нужно приложение для вашего бизнеса? Exclusive Apps сделает его под ваш заказ. Пришлите ТЗ!", ad),
    ]

def ep_s2e2():
    def fly(c, t, T):
        for i, col in enumerate([(255, 90, 160), (80, 230, 255), (255, 214, 64)]):
            x = ((t * 260 + i * 420) % (W + 400)) - 200; paste_c(c, car(col, True), x, 420 + i * 200, 0.7)
    def wave_pay(c, t, T):
        fly(c, t, T)
        paste_c(c, pill(["Оплата: взмах руки ✋"[:-2]], F("Bold", 46), (20, 20, 24), (255, 255, 255)), W / 2, 1000 - 400, pop((t - 0.3) / 0.4))
    return [
        ("N", "3026 год! Капсула открывается.", wake(future3026, "3026 ГОД", rob)),
        ("R", "Доброе утро, Озодбек. Вы проспали ровно 1000 лет.", talk_scene(future3026, rob, [("Доброе утро!", (80, 230, 255), (10, 30, 50), 64)], "sleepy")),
        ("O", "Робот?! Летающие машины?! А где Ташкент? А, вот он — прямо в облаках!", oz_scene(future3026, "shock", "up", "ТАШКЕНТ В ОБЛАКАХ?!", (255, 70, 70), (255, 255, 255), fly, True, tsz=62)),
        ("N", "Озодбек отправляется на экскурсию по будущему.", oz_scene(future3026, "happy", "wave", "Экскурсия: 3026", (255, 255, 255), (20, 20, 24), fly, tsz=64)),
        ("O", "Странно… Тут никто не платит деньгами. Просто машут рукой — и всё!", oz_scene(future3026, "neutral", "wave", None, extra=wave_pay)),
        ("O", "Ничего, у меня 67 миллиардов! Срочно в банк!", oz_scene(future3026, "happy", "up", "$67 МЛРД!", (120, 200, 110), (255, 255, 255), fly, tsz=100)),
        ("N", "Двери банка будущего открываются…", walk_bank(future3026, "ХРОН-БАНК 3026")),
        ("N", "Что стало с его миллиардами? Третья серия — завтра в 19:00!", next_scene("СЕРИЯ 3 — завтра в 19:00", "Сезон 2: что стало с миллиардами?")),
        ("N", "А ваше приложение мы сделаем не через 1000 лет, а быстро! Exclusive Apps — пришлите ТЗ!", ad),
    ]

def ep_s2e3():
    def chron(c, t, T):
        for i in range(3): paste_c(c, coin(), 300 + i * 240, 560, 0.9 * pop((t - 0.4 - i * 0.25) / 0.4))
    return [
        ("N", "Банк 3026 года. Всё блестит!", walk_bank(bank3026, "ХРОН-БАНК 3026")),
        ("O", "Здравствуйте! Хочу забрать свои 67 миллиардов долларов!", talk_scene(bank3026, rob, [("$67 000 000 000", (120, 200, 110), (255, 255, 255), 64)], "happy", "up")),
        ("R", "Долларов? Доллары отменили 900 лет назад. Теперь всё измеряется в хронах.", talk_scene(bank3026, rob, [("Доллары отменены", (255, 70, 70), (255, 255, 255), 58), ("Валюта: ХРОН", (80, 230, 255), (10, 30, 50), 64)], "shock")),
        ("O", "В хронах?! И сколько у меня хронов?", oz_scene(bank3026, "shock", "up", "ХРОНЫ?!", (80, 230, 255), (10, 30, 50), shake=True, tsz=100)),
        ("R", "Пересчитываю… Ваши 67 миллиардов — это ровно 3 хрона.", (lambda BG: (lambda t, T, talk: (lambda c: (paste_c(c, rob(talk and int(t * 7) % 2 == 0), W / 2, 1150, 1.0), badge(c, "$67 млрд = 3 ХРОНА", t, 300, (255, 214, 64), (20, 20, 24), 66, 0.8), chron(c, t, T), c)[-1])(BG.copy())))(bank3026())),
        ("O", "Три?! А что можно купить на 3 хрона?", oz_scene(bank3026, "sad", "up", "ВСЕГО 3?!", (255, 70, 70), (255, 255, 255), chron, tsz=100)),
        ("R", "Одну чашку чая. Без сахара.", (lambda BG: (lambda t, T, talk: (lambda c: (paste_c(c, rob(talk and int(t * 7) % 2 == 0), 300, 900, 0.85), paste_c(c, tea(), 760, 1150, 1.3 * pop((t - 0.3) / 0.4)), badge(c, "1 чай = 3 хрона", t, 300, (255, 255, 255), (20, 20, 24), 64), c)[-1])(BG.copy())))(bank3026())),
        ("O", "Тысячу лет спал — ради чашки чая?!", oz_scene(bank3026, "shock", "up", "РАДИ ЧАЯ?!", (255, 70, 70), (255, 255, 255), lambda c, t, T: paste_c(c, tea(), 840, 760, 0.8), True, tsz=100)),
        ("N", "Мораль: деньги меняются, а хорошие идеи — нет! Конец второго сезона.", next_scene("КОНЕЦ 2 СЕЗОНА", "Деньги меняются — идеи остаются")),
        ("N", "Есть идея для приложения? Не ждите 1000 лет — Exclusive Apps сделает его под ваш заказ. Пришлите ТЗ!", ad),
    ]

if __name__ == "__main__":
    ep, A, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
    SHEET = sys.argv[4] if len(sys.argv) > 4 else None
    rows = globals()["ep_" + ep]()
    COL["R"] = (160, 240, 255)
    lines = [(f"{A}/{i:02d}.wav", txt, who) for i, (who, txt, _) in enumerate(rows)]
    make_episode(lines, [r[2] for r in rows], OUT, f"/home/claude/wd_{ep}", SHEET)
