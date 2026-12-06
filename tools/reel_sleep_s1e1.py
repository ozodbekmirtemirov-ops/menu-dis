"""Сериал «Вклад на 1000 лет», сезон 1, серия 1 (06.12, 20:00): 1026 год → банк → капсула → засыпает."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sleep1000_kit import *

A = sys.argv[1]            # папка с репликами 00..10.wav (уже обрезаны, atempo 1.25)
OUT = sys.argv[2]
SHEET = sys.argv[3] if len(sys.argv) > 3 else None
WD = "/home/claude/ep1/wd"; os.makedirs(WD, exist_ok=True)
def fast(n):
    o = f"{WD}/f{n}.wav"
    if not os.path.exists(o):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/{n}.wav", "-af", "atempo=1.08", "-ar", "44100", "-ac", "1", o], check=True)
    return o

CITY = old_city(); BANK = bank_inside()

def s_intro(t, T, talk):
    c = CITY.copy()
    badge(c, "1026 ГОД", t, 260, (255, 214, 64), (40, 20, 20), 110)
    paste_c(c, ch("happy", "up"), W / 2, 1180 + 10 * math.sin(t * 6), 0.95)
    for i in range(3):
        paste_c(c, money(1), 300 + i * 240, 760 - 30 * math.sin(t * 3 + i), 0.8 * pop((t - 0.4 - i * 0.15) / 0.4))
    badge(c, "$1000", t, 560, (120, 200, 110), (255, 255, 255), 80, 0.9)
    return c

def s_want(t, T, talk):
    c = CITY.copy()
    paste_c(c, ch("happy" if talk and int(t * 7) % 2 else "neutral", "phone" if False else "up"), W / 2, 1180, 0.95)
    badge(c, "Куда вложить? 🤔"[:-2], t, 420, (255, 255, 255), (20, 20, 24), 64)
    paste_c(c, money(3), W / 2, 640 + 15 * math.sin(t * 4), 1.0 * pop(t / 0.4))
    return c

def s_bank_out(t, T, talk):
    c = CITY.copy(); d = ImageDraw.Draw(c)
    s = 1 + 0.05 * t
    d.rectangle([150, 560, 930, 1480], fill=(196, 150, 96)); d.pieslice([150, 380, 930, 760], 180, 360, fill=(196, 150, 96))
    d.rectangle([390, 980, 690, 1480], fill=(90, 54, 30)); d.pieslice([390, 860, 690, 1100], 180, 360, fill=(90, 54, 30))
    p = pill(["БАНК • с 826 года"], F("Black", 54), (60, 30, 20), (255, 226, 150)); paste_c(c, p, W / 2, 700, pop(t / 0.4))
    paste_c(c, ch("neutral", "down"), 300 + 120 * ease(t / T), 1250, 0.7)
    return c

def s_banker(text_pills):
    def f(t, T, talk):
        c = BANK.copy()
        paste_c(c, bk(talk and int(t * 7) % 2 == 0), W / 2 + 120, 880, 1.0)
        counter(ImageDraw.Draw(c))
        paste_c(c, ch("neutral", "down"), 230, 1280, 0.62)
        for i, (txt, bg, fg) in enumerate(text_pills):
            p = pill([txt], F("Black", 56), fg, bg); paste_c(c, p, W / 2, 230 + i * 130, pop((t - 0.3 - i * 0.9) / 0.4))
        return c
    return f

def s_shock(t, T, talk):
    c = BANK.copy()
    sh = 8 * math.sin(t * 40) if t < 0.6 else 0
    paste_c(c, ch("shock", "up"), W / 2 + sh, 1060, 1.25)
    badge(c, "1000 ЛЕТ?!", t, 300, (255, 70, 70), (255, 255, 255), 120)
    return c

def s_capsule(t, T, talk):
    c = BANK.copy()
    paste_c(c, capsule(0.6 + 0.4 * math.sin(t * 5)), W / 2, 1270, 1.0 * pop((t - 0.2) / 0.5))
    paste_c(c, bk(talk and int(t * 7) % 2 == 0, True), 300, 760, 0.85)
    badge(c, "КАПСУЛА СНА", t, 260, (80, 220, 255), (10, 30, 50), 76, 0.4)
    badge(c, "→ 2026 год", t, 400, (255, 255, 255), (20, 20, 24), 56, 1.0)
    return c

def s_deal(t, T, talk):
    c = BANK.copy()
    paste_c(c, ch("happy", "wave"), W / 2 - 230, 1000, 0.85)
    paste_c(c, capsule(0.8), W / 2 + 120, 1420, 0.9)
    k = ease((t - 0.3) / 1.2)
    paste_c(c, money(3), W / 2 - 100 + 430 * k, 900 - 260 * math.sin(k * math.pi), 0.9)
    badge(c, "Была не была!", t, 260, (255, 214, 64), (20, 20, 24), 72)
    return c

def s_sleep(t, T, talk):
    c = BANK.copy()
    dark = Image.new("RGBA", (W, H), (0, 0, 20, int(110 * ease(t / T))));
    inside = ch("sleepy", "down").resize((240, 386), Image.LANCZOS).rotate(90, expand=True)
    c.alpha_composite(dark)
    paste_c(c, capsule(0.9, ease((t - 0.2) / 1.2), inside), W / 2, 1100, 1.15)
    zzz(c, t, W / 2 + 160, 900)
    yr = int(1026 + 1000 * ease((t - 1.5) / max(0.5, T - 1.7)) ** 3)
    badge(c, f"{yr} год", 1, 280, (255, 255, 255), (20, 20, 24), 90, 0)
    return c

def s_next(t, T, talk):
    return end_card(t, T, "СЕРИЯ 2 — завтра в 19:00", "Что он увидит в 2026 году?")

LINES = [
    (fast("00"), "1026 год. Озодбеку 13 лет, и у него есть целая тысяча долларов!", "N"),
    (fast("02"), "Хочу, чтобы мои деньги работали! Куда бы их вложить?", "O"),
    (fast("03"), "Он заходит в самый старый банк города.", "N"),
    (fast("04"), "Вклад под 1,8% в год. Но забрать можно только через 1000 лет.", "B"),
    (fast("05"), "Тысячу лет?! Да я столько не проживу!", "O"),
    (fast("06"), "Для этого у нас есть капсула сна. Ложитесь — проснётесь в 2026 году.", "B"),
    (fast("07"), "Эх, была не была! Деньги — в банк, а я — в капсулу!", "O"),
    (fast("08"), "Крышка закрывается… Озодбек засыпает на тысячу лет.", "N"),
    (fast("09"), "Что он увидит в 2026-м? Вторая серия — завтра в 19:00!", "N"),
    (fast("10"), "А пока он спит — Exclusive Apps сделает приложение под ваш заказ. Пришлите ТЗ!", "N"),
]
SCENES = [s_intro, s_want, s_bank_out,
          s_banker([("Вклад: 1,8% в год", (255, 214, 64), (40, 20, 20)), ("Срок: 1000 лет", (255, 255, 255), (20, 20, 24))]),
          s_shock, s_capsule, s_deal, s_sleep, s_next, ad_card]
make_episode(LINES, SCENES, OUT, WD, SHEET)
