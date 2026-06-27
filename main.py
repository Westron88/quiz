"""
main.py — Pygame GUI Quiz  (updated)
New features:
  - MODE_ALL: all questions from both subjects shuffled together
  - MODE_RELAXED: no time limit per question (calm quiz)
  - Both new modes selectable from the main menu
"""

import pygame
import time
import os
import sys
import math
import random

from questions import SUBJECT_QUESTIONS, PASSING_PERCENT, TIME_LIMIT, make_all_questions

# ── Paths ─────────────────────────────────────────────────────────────────────
ASSET_DIR = os.path.join(os.path.dirname(__file__), "assets")
HISTORY   = os.path.join(os.path.dirname(__file__), "history.txt")

# ── Palette ───────────────────────────────────────────────────────────────────
C_BG       = (15,  18,  40)
C_PANEL    = (22,  28,  55)
C_ACCENT   = (60, 130, 240)
C_GREEN    = (60, 210, 120)
C_RED      = (230,  70,  70)
C_YELLOW   = (240, 190,  50)
C_WHITE    = (230, 235, 255)
C_GRAY     = (100, 110, 140)
C_INPUT_BG = (28,  35,  65)
C_INPUT_BD = (60, 130, 240)
C_PURPLE   = (160,  80, 240)
C_TEAL     = (40,  200, 200)

# ── Quiz modes ────────────────────────────────────────────────────────────────
MODE_NORMAL  = "normal"    # subject + difficulty, 10 s timer
MODE_ALL     = "all"       # all questions shuffled, 10 s timer
MODE_RELAXED = "relaxed"   # subject + difficulty, NO timer

# ── States ────────────────────────────────────────────────────────────────────
STATE_NAME        = "name"
STATE_MENU        = "menu"
STATE_SUBJECT     = "subject"
STATE_DIFFICULTY  = "difficulty"
STATE_QUIZ        = "quiz"
STATE_RESULT      = "result"
STATE_LEADERBOARD = "leaderboard"
STATE_SETTINGS    = "settings"

# ── Translations ──────────────────────────────────────────────────────────────
LANG = {
    "en": {
        "title":            "QUIZ GAME",
        "enter_name":       "Enter your name to begin",
        "continue":         "Continue →",
        "hello":            "Hello, {}!",
        "start":            ">>  Start Quiz",
        "mode_all":         "All Questions",
        "mode_relaxed":     "Relaxed Mode",
        "leaderboard":      "   Leaderboard",
        "settings":         "   Settings",
        "exit":             "Exit",
        "passing":          "Passing % is 50%",
        "question":         "Question {} / {}",
        "submit":           "Submit →",
        "correct":          "✓ Correct!",
        "wrong":            "✗ Wrong!",
        "slow":             "Too slow!",
        "result":           "RESULT",
        "score":            "Score: {} / {}",
        "success":          "Success: {}%",
        "total_time":       "Total time: {} sec",
        "aced":             "★ You aced the test!",
        "great":            "✓ Great job!",
        "better":           "Better next time",
        "back":             "← Back to Menu",
        "top5":             "TOP 5",
        "no_records":       "No records yet. Play to get on the board!",
        "passed":           "PASSED",
        "failed":           "FAILED",
        "settings_title":   "SETTINGS",
        "language":         "Language:",
        "difficulty":       "Difficulty:",
        "fullscreen":       "Fullscreen:",
        "music":            "Music Volume:",
        "sfx":              "Click Volume:",
        "on":               "ON",
        "off":              "OFF",
        "easy":             "Easy (5Q)",
        "medium":           "Medium (10Q)",
        "hard":             "Hard (15Q)",
        "saved":            "Saved!",
        "placeholder":      "Type here…",
        "headers":          ["#", "Name", "Score", "%", "Time", "Status"],
        "pick_diff":        "Choose Difficulty",
        "diff_easy":        "🟢  Easy",
        "diff_medium":      "🟡  Medium",
        "diff_hard":        "🔴  Hard",
        "diff_easy_sub":    "5 questions · 10 s each",
        "diff_medium_sub":  "10 questions · 10 s each",
        "diff_hard_sub":    "15 questions · 10 s each",
        "pick_subject":     "Choose Subject",
        "subj_math":        "🔢  Math",
        "subj_history":     "🖥️PC Components",
        "subj_math_sub":    "Numbers & logic",
        "subj_history_sub": "Hardware & specs",
        # ── new mode strings
        "mode_all_title":   "ALL QUESTIONS",
        "mode_all_sub":     "30 questions · Math + PC · shuffled",
        "mode_relaxed_title":"RELAXED MODE",
        "mode_relaxed_sub": "No time limit · answer at your own pace",
        "no_timer":         "∞  No time limit",
        "mode_badge_all":   "All Topics",
        "mode_badge_relaxed":"Relaxed",
    },
    "ua": {
        "title":            "ВІКТОРИНА",
        "enter_name":       "Введіть своє ім'я",
        "continue":         "Далі →",
        "hello":            "Привіт, {}!",
        "start":            ">>  Почати",
        "mode_all":         "Всі питання",
        "mode_relaxed":     "Спокійний режим",
        "leaderboard":      "   Рейтинг",
        "settings":         "   Налаштування",
        "exit":             "Вийти",
        "passing":          "Прохідний % — 50%",
        "question":         "Питання {} / {}",
        "submit":           "Відповісти →",
        "correct":          "✓ Правильно!",
        "wrong":            "✗ Неправильно!",
        "slow":             "Занадто повільно!",
        "result":           "РЕЗУЛЬТАТ",
        "score":            "Рахунок: {} / {}",
        "success":          "Успіх: {}%",
        "total_time":       "Загальний час: {} сек",
        "aced":             "★ Ідеально!",
        "great":            "✓ Чудова робота!",
        "better":           "Наступного разу краще",
        "back":             "← Назад",
        "top5":             "ТОП 5",
        "no_records":       "Записів немає. Зіграйте, щоб потрапити в рейтинг!",
        "passed":           "ПРОЙДЕНО",
        "failed":           "НЕ ПРОЙДЕНО",
        "settings_title":   "НАЛАШТУВАННЯ",
        "language":         "Мова:",
        "difficulty":       "Складність:",
        "fullscreen":       "Повний екран:",
        "music":            "Гучність музики:",
        "sfx":              "Гучність кліків:",
        "on":               "УВІМК",
        "off":              "ВИМК",
        "easy":             "Легко (5П)",
        "medium":           "Середньо (10П)",
        "hard":             "Важко (15П)",
        "saved":            "Збережено!",
        "placeholder":      "Введіть тут…",
        "headers":          ["#", "Ім'я", "Рахунок", "%", "Час", "Статус"],
        "pick_diff":        "Оберіть складність",
        "diff_easy":        "🟢  Легко",
        "diff_medium":      "🟡  Середньо",
        "diff_hard":        "🔴  Важко",
        "diff_easy_sub":    "5 питань · 10 с кожне",
        "diff_medium_sub":  "10 питань · 10 с кожне",
        "diff_hard_sub":    "15 питань · 10 с кожне",
        "pick_subject":     "Оберіть тему",
        "subj_math":        "🔢  Математика",
        "subj_history":     "🖥️Комплектуючі ПК",
        "subj_math_sub":    "Числа та логіка",
        "subj_history_sub": "Апаратне забезпечення",
        "mode_all_title":   "ВСІ ПИТАННЯ",
        "mode_all_sub":     "30 питань · Математика + ПК · перемішано",
        "mode_relaxed_title":"СПОКІЙНИЙ РЕЖИМ",
        "mode_relaxed_sub": "Без ліміту часу · відповідайте у своєму темпі",
        "no_timer":         "∞  Без ліміту часу",
        "mode_badge_all":   "Всі теми",
        "mode_badge_relaxed":"Спокійний",
    },
    "pl": {
        "title":            "QUIZ",
        "enter_name":       "Wpisz swoje imię",
        "continue":         "Dalej →",
        "hello":            "Cześć, {}!",
        "start":            ">>  Rozpocznij Quiz",
        "mode_all":         "Wszystkie pytania",
        "mode_relaxed":     "Tryb spokojny",
        "leaderboard":      "   Ranking",
        "settings":         "   Ustawienia",
        "exit":             "Wyjdź",
        "passing":          "Próg zaliczenia: 50%",
        "question":         "Pytanie {} / {}",
        "submit":           "Odpowiedz →",
        "correct":          "✓ Dobrze!",
        "wrong":            "✗ Źle!",
        "slow":             "Za wolno!",
        "result":           "WYNIK",
        "score":            "Wynik: {} / {}",
        "success":          "Sukces: {}%",
        "total_time":       "Łączny czas: {} sek",
        "aced":             "★ Idealnie!",
        "great":            "✓ Świetna robota!",
        "better":           "Następnym razem lepiej",
        "back":             "← Powrót",
        "top5":             "TOP 5",
        "no_records":       "Brak rekordów. Zagraj, aby się pojawić!",
        "passed":           "ZALICZONE",
        "failed":           "NIEZALICZONE",
        "settings_title":   "USTAWIENIA",
        "language":         "Język:",
        "difficulty":       "Trudność:",
        "fullscreen":       "Pełny ekran:",
        "music":            "Głośność muzyki:",
        "sfx":              "Głośność kliknięć:",
        "on":               "WŁ",
        "off":              "WYŁ",
        "easy":             "Łatwy (5P)",
        "medium":           "Średni (10P)",
        "hard":             "Trudny (15P)",
        "saved":            "Zapisano!",
        "placeholder":      "Wpisz tutaj…",
        "headers":          ["#", "Imię", "Wynik", "%", "Czas", "Status"],
        "pick_diff":        "Wybierz poziom",
        "diff_easy":        "🟢  Łatwy",
        "diff_medium":      "🟡  Średni",
        "diff_hard":        "🔴  Trudny",
        "diff_easy_sub":    "5 pytań · 10 s każde",
        "diff_medium_sub":  "10 pytań · 10 s każde",
        "diff_hard_sub":    "15 pytań · 10 s każde",
        "pick_subject":     "Wybierz temat",
        "subj_math":        "🔢  Matematyka",
        "subj_history":     "🖥️Podzespoły PC",
        "subj_math_sub":    "Liczby i logika",
        "subj_history_sub": "Sprzęt i specyfikacje",
        "mode_all_title":   "WSZYSTKIE PYTANIA",
        "mode_all_sub":     "30 pytań · Mat + PC · losowo",
        "mode_relaxed_title":"TRYB SPOKOJNY",
        "mode_relaxed_sub": "Bez limitu czasu · odpowiadaj we własnym tempie",
        "no_timer":         "∞  Bez limitu czasu",
        "mode_badge_all":   "Wszystkie tematy",
        "mode_badge_relaxed":"Spokojny",
    },
}


# ─────────────────────────────────────────────────────────────────────────────
class Button:
    def __init__(self, x, y, w, h, text, color=None, text_color=None):
        self.rect       = pygame.Rect(x, y, w, h)
        self.text       = text
        self.color      = color or C_ACCENT
        self.text_color = text_color or C_WHITE
        self.hovered    = False

    def draw(self, surf, font, btn_img=None):
        if btn_img:
            img = pygame.transform.scale(btn_img, (self.rect.width, self.rect.height))
            img.set_alpha(180 if self.hovered else 255)
            surf.blit(img, self.rect.topleft)
        else:
            col = tuple(min(255, c + 30) for c in self.color) if self.hovered else self.color
            pygame.draw.rect(surf, col, self.rect, border_radius=12)
            pygame.draw.rect(surf, C_WHITE, self.rect, 2, border_radius=12)
        lbl = font.render(self.text, True, self.text_color)
        surf.blit(lbl, lbl.get_rect(center=self.rect.center))

    def update(self, mx, my):
        self.hovered = self.rect.collidepoint(mx, my)

    def clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
                and self.rect.collidepoint(event.pos))


# ─────────────────────────────────────────────────────────────────────────────
class Slider:
    def __init__(self, x, y, w, h, value=1.0):
        self.rect     = pygame.Rect(x, y, w, h)
        self.value    = max(0.0, min(1.0, value))
        self.dragging = False

    def handle(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.dragging = True
                self._set_from_x(event.pos[0])
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            self._set_from_x(event.pos[0])

    def _set_from_x(self, x):
        self.value = max(0.0, min(1.0, (x - self.rect.x) / self.rect.width))

    def draw(self, surf):
        pygame.draw.rect(surf, C_GRAY, self.rect, border_radius=4)
        filled = pygame.Rect(self.rect.x, self.rect.y,
                             int(self.rect.width * self.value), self.rect.height)
        pygame.draw.rect(surf, C_ACCENT, filled, border_radius=4)
        kx = self.rect.x + int(self.rect.width * self.value)
        pygame.draw.circle(surf, C_WHITE, (kx, self.rect.centery), self.rect.height)


# ─────────────────────────────────────────────────────────────────────────────
class InputBox:
    def __init__(self, x, y, w, h, placeholder=""):
        self.rect        = pygame.Rect(x, y, w, h)
        self.text        = ""
        self.placeholder = placeholder
        self.active      = True

    def handle(self, event):
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key not in (pygame.K_RETURN, pygame.K_KP_ENTER):
                if len(self.text) < 40:
                    self.text += event.unicode

    def draw(self, surf, font):
        pygame.draw.rect(surf, C_INPUT_BG, self.rect, border_radius=10)
        pygame.draw.rect(surf, C_INPUT_BD, self.rect, 2, border_radius=10)
        disp = self.text if self.text else self.placeholder
        col  = C_WHITE if self.text else C_GRAY
        lbl  = font.render(disp, True, col)
        surf.blit(lbl, (self.rect.x + 14, self.rect.centery - lbl.get_height() // 2))

    def value(self):
        return self.text.strip().lower()

    def clear(self):
        self.text = ""


# ─────────────────────────────────────────────────────────────────────────────
def load_leaderboard():
    records = []
    if not os.path.exists(HISTORY):
        return records
    with open(HISTORY, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) >= 4:
                try:
                    records.append({
                        "name":    parts[0].replace("|", ","),
                        "score":   int(parts[1]),
                        "percent": int(parts[2]),
                        "time":    int(parts[3]),
                    })
                except ValueError:
                    pass
    records = [r for r in records if r["percent"] >= PASSING_PERCENT]
    records.sort(key=lambda r: (-r["percent"], r["time"]))
    return records[:5]


def save_record(name, score, percent, total_time):
    safe_name = name.replace(",", "|")
    with open(HISTORY, "a", encoding="utf-8") as f:
        f.write(f"{safe_name},{score},{percent},{total_time}\n")


def draw_centered(surf, font, text, y, color=C_WHITE, offset_x=0):
    lbl = font.render(text, True, color)
    w   = surf.get_width()
    surf.blit(lbl, (w // 2 - lbl.get_width() // 2 + offset_x, y))


def wrap_text(font, text, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if font.size(test)[0] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ─────────────────────────────────────────────────────────────────────────────
def main():
    pygame.init()
    pygame.mixer.init()

    lang         = "en"
    subject      = "math"
    difficulty   = "medium"
    quiz_mode    = MODE_NORMAL   # current quiz mode
    fullscreen   = False
    music_vol    = 0.7
    sfx_vol      = 1.0
    save_msg_t   = 0
    menu_t       = 0.0
    lb_cache     = None

    def T(key, *args):
        s = LANG[lang].get(key, key)
        return s.format(*args) if args else s

    def make_screen():
        nonlocal screen, W, H, bg
        flags = pygame.FULLSCREEN if fullscreen else 0
        if fullscreen:
            info = pygame.display.Info()
            W, H = info.current_w, info.current_h
        else:
            W, H = 900, 650
        screen = pygame.display.set_mode((W, H), flags)
        try:
            raw = pygame.image.load(os.path.join(ASSET_DIR, "background.png")).convert()
            bg  = pygame.transform.scale(raw, (W, H))
        except Exception:
            bg = None

    W, H   = 900, 650
    screen = None
    bg     = None
    make_screen()
    pygame.display.set_caption("Quiz Game")
    clock = pygame.time.Clock()

    def font(size, bold=False):
        return pygame.font.SysFont("Segoe UI", size, bold=bold)

    f_title = font(52, bold=True)
    f_big   = font(32, bold=True)
    f_med   = font(24)
    f_small = font(18)
    f_input = font(22)

    def _make_emoji_font(size):
        for name in ("Segoe UI Emoji", "Apple Color Emoji",
                     "Noto Color Emoji", "Noto Emoji", "Symbola"):
            f = pygame.font.SysFont(name, size)
            test = f.render("\U0001F3B5", True, (255, 255, 255))
            if test.get_width() > 4:
                return f
        return pygame.font.SysFont("Segoe UI", size)

    f_emoji_big   = _make_emoji_font(28)
    f_emoji_med   = _make_emoji_font(22)
    f_emoji_small = _make_emoji_font(16)

    def _is_emoji(ch):
        cp = ord(ch)
        return (0x1F300 <= cp <= 0x1FAFF
             or 0x2600  <= cp <= 0x27BF
             or 0x1F100 <= cp <= 0x1F1FF)

    def render_mixed(text, text_font, emoji_font, color):
        if not text:
            return pygame.Surface((1, text_font.get_height()), pygame.SRCALPHA)
        runs, cur_emoji, cur_str = [], None, ""
        for ch in text:
            e = _is_emoji(ch)
            if cur_emoji is None:
                cur_emoji, cur_str = e, ch
            elif e == cur_emoji:
                cur_str += ch
            else:
                runs.append((cur_emoji, cur_str))
                cur_emoji, cur_str = e, ch
        runs.append((cur_emoji, cur_str))
        surfs = [((emoji_font if is_e else text_font).render(s, True, color))
                 for is_e, s in runs]
        h       = max(s.get_height() for s in surfs)
        total_w = sum(s.get_width() for s in surfs)
        out = pygame.Surface((max(total_w, 1), h), pygame.SRCALPHA)
        x = 0
        for s in surfs:
            out.blit(s, (x, (h - s.get_height()) // 2))
            x += s.get_width()
        return out

    def draw_mixed_centered(surf, text, text_font, emoji_font, y, color=C_WHITE):
        s = render_mixed(text, text_font, emoji_font, color)
        surf.blit(s, (surf.get_width() // 2 - s.get_width() // 2, y))

    try:
        btn_img = pygame.image.load(os.path.join(ASSET_DIR, "button.png")).convert_alpha()
    except Exception:
        btn_img = None

    try:
        click_sfx = pygame.mixer.Sound(os.path.join(ASSET_DIR, "explotiopn_2.mp3"))
        click_sfx.set_volume(sfx_vol)
    except Exception:
        click_sfx = None

    menu_music_path = os.path.join(ASSET_DIR, "bbad_cartel.mp3")
    quiz_music_path = os.path.join(ASSET_DIR, "quiz_music.mp3")
    has_menu_music  = os.path.exists(menu_music_path)
    has_quiz_music  = os.path.exists(quiz_music_path)
    _current_track  = [None]

    def _load_and_play(path):
        if _current_track[0] == path:
            return
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(music_vol)
            pygame.mixer.music.play(-1)
            _current_track[0] = path
        except Exception as e:
            print(f"[warn] could not play {path}: {e}")

    def start_menu_music():
        if has_menu_music and music_vol > 0:
            _load_and_play(menu_music_path)

    def start_music():
        if has_quiz_music and music_vol > 0:
            _load_and_play(quiz_music_path)

    def stop_music():
        try:
            pygame.mixer.music.stop()
            _current_track[0] = None
        except Exception:
            pass

    def play_click():
        if click_sfx:
            click_sfx.set_volume(sfx_vol)
            click_sfx.play()

    slider_music = Slider(0, 0, 220, 8, music_vol)
    slider_sfx   = Slider(0, 0, 220, 8, sfx_vol)

    state            = STATE_NAME
    player_name      = ""
    quiz_index       = 0
    score            = 0
    quiz_start       = 0.0
    q_start          = 0.0
    feedback         = ""
    feedback_timer   = 0.0
    result           = {}
    active_questions = SUBJECT_QUESTIONS[subject][difficulty]

    input_box = InputBox(0, 0, 440, 52, placeholder=T("placeholder"))

    DANCE_COLORS = [
        (255,  50, 100),
        (255, 200,   0),
        ( 50, 220, 255),
        (180,  50, 255),
        ( 50, 255, 120),
        (255, 120,  30),
    ]

    running = True
    while running:
        dt     = clock.tick(60) / 1000.0
        mx, my = pygame.mouse.get_pos()
        events = pygame.event.get()

        for ev in events:
            if ev.type == pygame.QUIT:
                running = False
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_F11:
                fullscreen = not fullscreen
                make_screen()
                slider_music = Slider(0, 0, 220, 8, music_vol)
                slider_sfx   = Slider(0, 0, 220, 8, sfx_vol)

        menu_t += dt

        if bg:
            screen.blit(bg, (0, 0))
        else:
            screen.fill(C_BG)

        panel = pygame.Surface((W - 100, H - 60), pygame.SRCALPHA)
        panel.fill((15, 18, 45, 190))
        screen.blit(panel, (50, 30))

        cx = W // 2

        # ══ NAME ══════════════════════════════════════════════════════════════
        if state == STATE_NAME:
            start_menu_music()
            input_box.placeholder = T("placeholder")
            draw_centered(screen, f_title, T("title"),      int(H * 0.14), C_ACCENT)
            draw_centered(screen, f_med,   T("enter_name"), int(H * 0.26), C_GRAY)

            input_box.rect = pygame.Rect(cx - 220, int(H * 0.46), 440, 52)
            for ev in events:
                input_box.handle(ev)
            input_box.draw(screen, f_input)

            btn_cont = Button(cx - 110, int(H * 0.58), 220, 52, T("continue"))
            btn_cont.update(mx, my)
            btn_cont.draw(screen, f_med, btn_img)

            for ev in events:
                go = (btn_cont.clicked(ev) or
                      (ev.type == pygame.KEYDOWN and ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER)))
                if go and input_box.value():
                    play_click()
                    player_name = input_box.text.strip().capitalize()
                    input_box.clear()
                    state = STATE_MENU

        # ══ MENU ══════════════════════════════════════════════════════════════
        elif state == STATE_MENU:
            start_menu_music()
            flash_idx   = int(menu_t * 2) % len(DANCE_COLORS)
            flash_col   = DANCE_COLORS[flash_idx]
            flash_alpha = int(40 + 20 * math.sin(menu_t * 6))
            flash_surf  = pygame.Surface((W, H), pygame.SRCALPHA)
            flash_surf.fill((*flash_col, flash_alpha))
            screen.blit(flash_surf, (0, 0))

            bounce = int(10 * math.sin(menu_t * 5))
            title_col_idx = int(menu_t * 3) % len(DANCE_COLORS)
            draw_centered(screen, f_title, T("title"),
                          int(H * 0.10) + bounce, DANCE_COLORS[title_col_idx])

            hello_str  = T("hello", player_name)
            char_surfs = []
            for i, ch in enumerate(hello_str):
                col_i = DANCE_COLORS[(i + int(menu_t * 4)) % len(DANCE_COLORS)]
                f_ch  = f_emoji_med if _is_emoji(ch) else f_med
                char_surfs.append(f_ch.render(ch, True, col_i))
            total_w = sum(s.get_width() for s in char_surfs)
            sx      = cx - total_w // 2
            for i, (ch, s) in enumerate(zip(hello_str, char_surfs)):
                wy = int(H * 0.22) + int(6 * math.sin(menu_t * 8 + i * 0.5))
                screen.blit(s, (sx, wy))
                sx += s.get_width()

            # ── 6 menu buttons ────────────────────────────────────────────────
            bw, bh, gap = 260, 50, 10
            by = int(H * 0.32)

            pulse = 0.5 + 0.5 * math.sin(menu_t * 4)
            start_col = tuple(int(a + (b - a) * pulse)
                              for a, b in zip(C_ACCENT, DANCE_COLORS[int(menu_t*2)%len(DANCE_COLORS)]))

            b_start   = Button(cx - bw//2, by,                bw, bh, T("start"),        color=start_col)
            b_all     = Button(cx - bw//2, by + (bh+gap),     bw, bh, T("mode_all"),     color=C_PURPLE)
            b_relaxed = Button(cx - bw//2, by + (bh+gap)*2,   bw, bh, T("mode_relaxed"), color=C_TEAL)
            b_leader  = Button(cx - bw//2, by + (bh+gap)*3,   bw, bh, T("leaderboard"),  color=C_ACCENT)
            b_sett    = Button(cx - bw//2, by + (bh+gap)*4,   bw, bh, T("settings"),     color=C_ACCENT)
            b_exit    = Button(cx - bw//2, by + (bh+gap)*5,   bw, bh, T("exit"),         color=(150, 50, 50))

            for b in (b_start, b_all, b_relaxed, b_leader, b_sett, b_exit):
                b.update(mx, my)
                b.draw(screen, f_big, btn_img)

            for ev in events:
                if b_start.clicked(ev):
                    play_click()
                    quiz_mode = MODE_NORMAL
                    state     = STATE_SUBJECT
                if b_all.clicked(ev):
                    play_click()
                    quiz_mode        = MODE_ALL
                    active_questions = make_all_questions()
                    quiz_index = 0; score = 0; feedback = ""
                    quiz_start = time.time(); q_start = time.time()
                    input_box.clear()
                    start_music()
                    state = STATE_QUIZ
                if b_relaxed.clicked(ev):
                    play_click()
                    quiz_mode = MODE_RELAXED
                    state     = STATE_SUBJECT
                if b_leader.clicked(ev):
                    play_click()
                    lb_cache = None
                    state    = STATE_LEADERBOARD
                if b_sett.clicked(ev):
                    play_click(); state = STATE_SETTINGS
                if b_exit.clicked(ev):
                    running = False

        # ══ SUBJECT PICKER ════════════════════════════════════════════════════
        elif state == STATE_SUBJECT:
            start_menu_music()
            draw_centered(screen, f_title, T("pick_subject"), int(H * 0.12), C_ACCENT)

            # Show mode badge
            if quiz_mode == MODE_RELAXED:
                badge_txt = T("mode_badge_relaxed")
                badge_col = C_TEAL
            else:
                badge_txt = ""
                badge_col = C_WHITE
            if badge_txt:
                b_surf = render_mixed(badge_txt, f_small, f_emoji_small, badge_col)
                screen.blit(b_surf, (cx - b_surf.get_width()//2, int(H * 0.22)))

            card_w, card_h = 290, 150
            gap    = 30
            subj_defs = [
                ("math",    T("subj_math"),    T("subj_math_sub"),    C_ACCENT),
                ("english", T("subj_history"), T("subj_history_sub"), C_GREEN),
            ]
            total  = len(subj_defs) * card_w + (len(subj_defs) - 1) * gap
            cx_off = (W - total) // 2
            cy_card = int(H * 0.32)

            for i, (skey, slbl, ssub, scol) in enumerate(subj_defs):
                cx_i  = cx_off + i * (card_w + gap)
                rect  = pygame.Rect(cx_i, cy_card, card_w, card_h)
                hover = rect.collidepoint(mx, my)
                sel   = (subject == skey)

                col_bg = tuple(min(255, c + (40 if hover else 0)) for c in C_PANEL)
                pygame.draw.rect(screen, col_bg, rect, border_radius=16)
                border_col = scol if sel else (C_GRAY if not hover else C_WHITE)
                pygame.draw.rect(screen, border_col, rect, 3 if sel else 1, border_radius=16)

                lbl = render_mixed(slbl, f_big, f_emoji_big, scol if sel else C_WHITE)
                screen.blit(lbl, lbl.get_rect(centerx=rect.centerx, y=rect.y + 36))

                sub = f_small.render(ssub, True, C_GRAY)
                screen.blit(sub, sub.get_rect(centerx=rect.centerx, y=rect.y + 90))

                if sel:
                    badge = f_small.render("selected", True, scol)
                    screen.blit(badge, badge.get_rect(centerx=rect.centerx, y=rect.y + 120))

                for ev in events:
                    if (ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1
                            and rect.collidepoint(ev.pos)):
                        play_click()
                        subject = skey

            btn_go = Button(cx - 130, int(H * 0.66), 260, 52, T("continue"), color=C_GREEN)
            btn_go.update(mx, my)
            btn_go.draw(screen, f_big, btn_img)

            btn_back2 = Button(cx - 130, int(H * 0.77), 260, 46, T("back"), color=C_GRAY)
            btn_back2.update(mx, my)
            btn_back2.draw(screen, f_med, btn_img)

            for ev in events:
                if btn_go.clicked(ev):
                    play_click()
                    state = STATE_DIFFICULTY
                if btn_back2.clicked(ev):
                    play_click(); state = STATE_MENU

        # ══ DIFFICULTY PICKER ═════════════════════════════════════════════════
        elif state == STATE_DIFFICULTY:
            start_menu_music()
            draw_centered(screen, f_title, T("pick_diff"), int(H * 0.12), C_ACCENT)

            # Show mode badge for relaxed
            if quiz_mode == MODE_RELAXED:
                b_surf = render_mixed(T("mode_badge_relaxed"), f_small, f_emoji_small, C_TEAL)
                screen.blit(b_surf, (cx - b_surf.get_width()//2, int(H * 0.22)))

            card_w, card_h = 220, 140
            gap    = 24
            total  = 3 * card_w + 2 * gap
            cx_off = (W - total) // 2

            diff_defs = [
                ("easy",   T("diff_easy"),   T("diff_easy_sub"),   C_GREEN),
                ("medium", T("diff_medium"), T("diff_medium_sub"), C_YELLOW),
                ("hard",   T("diff_hard"),   T("diff_hard_sub"),   C_RED),
            ]
            cy_card = int(H * 0.38)

            for i, (dkey, dlbl, dsub, dcol) in enumerate(diff_defs):
                cx_i  = cx_off + i * (card_w + gap)
                rect  = pygame.Rect(cx_i, cy_card, card_w, card_h)
                hover = rect.collidepoint(mx, my)
                sel   = (difficulty == dkey)

                col_bg = tuple(min(255, c + (40 if hover else 0)) for c in C_PANEL)
                pygame.draw.rect(screen, col_bg, rect, border_radius=16)
                border_col = dcol if sel else (C_GRAY if not hover else C_WHITE)
                pygame.draw.rect(screen, border_col, rect, 3 if sel else 1, border_radius=16)

                lbl = render_mixed(dlbl, f_big, f_emoji_big, dcol if sel else C_WHITE)
                screen.blit(lbl, lbl.get_rect(centerx=rect.centerx, y=rect.y + 28))

                sub = f_small.render(dsub, True, C_GRAY)
                screen.blit(sub, sub.get_rect(centerx=rect.centerx, y=rect.y + 80))

                if sel:
                    badge = f_small.render("selected", True, dcol)
                    screen.blit(badge, badge.get_rect(centerx=rect.centerx, y=rect.y + 112))

                for ev in events:
                    if (ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1
                            and rect.collidepoint(ev.pos)):
                        play_click()
                        difficulty = dkey

            btn_go = Button(cx - 130, int(H * 0.70), 260, 52, T("start"), color=C_GREEN)
            btn_go.update(mx, my)
            btn_go.draw(screen, f_big, btn_img)

            btn_back2 = Button(cx - 130, int(H * 0.81), 260, 46, T("back"), color=C_GRAY)
            btn_back2.update(mx, my)
            btn_back2.draw(screen, f_med, btn_img)

            for ev in events:
                if btn_go.clicked(ev):
                    play_click()
                    active_questions = SUBJECT_QUESTIONS[subject][difficulty]
                    quiz_index = 0; score = 0; feedback = ""
                    quiz_start = time.time(); q_start = time.time()
                    input_box.clear()
                    start_music()
                    state = STATE_QUIZ
                if btn_back2.clicked(ev):
                    play_click(); state = STATE_SUBJECT

        # ══ QUIZ ══════════════════════════════════════════════════════════════
        elif state == STATE_QUIZ:
            q_data  = active_questions[quiz_index]
            elapsed = time.time() - q_start

            # ── Progress bar ──────────────────────────────────────────────────
            prog_w = W - 140
            pygame.draw.rect(screen, C_PANEL, (70, int(H*0.08), prog_w, 14), border_radius=7)
            fill = int(prog_w * (quiz_index / len(active_questions)))
            if fill > 0:
                # Use mode colour for the bar
                bar_col = C_TEAL if quiz_mode == MODE_RELAXED else (C_PURPLE if quiz_mode == MODE_ALL else C_ACCENT)
                pygame.draw.rect(screen, bar_col, (70, int(H*0.08), fill, 14), border_radius=7)

            draw_centered(screen, f_small,
                          T("question", quiz_index + 1, len(active_questions)),
                          int(H * 0.12), C_GRAY)

            # ── Timer (or infinity badge) ─────────────────────────────────────
            if quiz_mode == MODE_RELAXED:
                # No timer — show a calm "∞ No time limit" badge
                inf_surf = render_mixed(T("no_timer"), f_med, f_emoji_med, C_TEAL)
                screen.blit(inf_surf, (cx - inf_surf.get_width()//2, int(H * 0.18)))
                remaining = None   # no timeout
            else:
                remaining = max(0.0, TIME_LIMIT - elapsed)
                t_col = C_GREEN if remaining > 3 else (C_YELLOW if remaining > 1.5 else C_RED)
                draw_centered(screen, f_big, f"{remaining:.1f}s", int(H * 0.18), t_col)

            # ── Mode badge in corner ──────────────────────────────────────────
            if quiz_mode == MODE_ALL:
                badge_s = render_mixed(T("mode_badge_all"), f_small, f_emoji_small, C_PURPLE)
                screen.blit(badge_s, (W - 150, 35))
            elif quiz_mode == MODE_RELAXED:
                badge_s = render_mixed(T("mode_badge_relaxed"), f_small, f_emoji_small, C_TEAL)
                screen.blit(badge_s, (W - 170, 35))

            # ── Question text ─────────────────────────────────────────────────
            lines = wrap_text(f_med, q_data["q"], W - 160)
            y0 = int(H * 0.30)
            for line in lines:
                draw_centered(screen, f_med, line, y0, C_WHITE)
                y0 += 34

            input_box.rect.topleft = (cx - 220, int(H * 0.50))
            for ev in events:
                input_box.handle(ev)
            input_box.draw(screen, f_input)

            sub = Button(cx - 100, int(H * 0.62), 200, 48, T("submit"))
            sub.update(mx, my)
            sub.draw(screen, f_med, btn_img)

            if feedback:
                fb_col  = C_GREEN if feedback == "correct" else (C_YELLOW if feedback == "slow" else C_RED)
                draw_centered(screen, f_big, T(feedback), int(H * 0.74), fb_col)

            def submit_answer():
                nonlocal quiz_index, score, feedback, feedback_timer, q_start, state, result
                ans    = input_box.value()
                q_time = time.time() - q_start
                input_box.clear()
                play_click()

                # In relaxed mode there is no time limit — never "slow"
                if quiz_mode != MODE_RELAXED and q_time > TIME_LIMIT:
                    feedback = "slow"
                elif ans == q_data["a"]:
                    feedback = "correct"
                    score   += 1
                else:
                    feedback = "wrong"

                feedback_timer = 0.9
                quiz_index    += 1

                if quiz_index >= len(active_questions):
                    stop_music()
                    total_time = round(time.time() - quiz_start)
                    pct        = round(score / len(active_questions) * 100)
                    save_record(player_name, score, pct, total_time)
                    result = {"score": score, "percent": pct, "time": total_time,
                              "total": len(active_questions)}
                    state  = STATE_RESULT
                else:
                    q_start = time.time()

            for ev in events:
                if sub.clicked(ev) and input_box.value():
                    submit_answer()
                if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    if input_box.value():
                        submit_answer()

            # Auto-submit on timeout (only for timed modes)
            if remaining is not None and remaining == 0 and state == STATE_QUIZ and not feedback:
                submit_answer()

            if feedback:
                feedback_timer -= dt
                if feedback_timer <= 0:
                    feedback = ""

        # ══ RESULT ════════════════════════════════════════════════════════════
        elif state == STATE_RESULT:
            pct = result["percent"]
            draw_centered(screen, f_title, T("result"),                                  int(H*0.14), C_ACCENT)
            draw_centered(screen, f_big,   T("score", result['score'], result['total']), int(H*0.29), C_WHITE)
            draw_centered(screen, f_big,   T("success", pct),                           int(H*0.38), C_WHITE)
            draw_centered(screen, f_med,   T("total_time", result['time']),             int(H*0.46), C_GRAY)

            if pct == 100:
                msg, col = T("aced"),   C_GREEN
            elif pct >= PASSING_PERCENT:
                msg, col = T("great"),  C_YELLOW
            else:
                msg, col = T("better"), C_RED
            draw_mixed_centered(screen, msg, f_big, f_emoji_big, int(H*0.55), col)

            btn_back = Button(cx - 130, int(H*0.76), 260, 50, T("back"))
            btn_back.update(mx, my)
            btn_back.draw(screen, f_med, btn_img)
            for ev in events:
                if btn_back.clicked(ev):
                    play_click()
                    start_menu_music()
                    state = STATE_MENU

        # ══ LEADERBOARD ═══════════════════════════════════════════════════════
        elif state == STATE_LEADERBOARD:
            draw_centered(screen, f_title, T("top5"), int(H*0.12), C_ACCENT)

            if lb_cache is None:
                lb_cache = load_leaderboard()
            records = lb_cache

            if not records:
                draw_centered(screen, f_med, T("no_records"), int(H*0.40), C_GRAY)
            else:
                headers = T("headers")
                cols    = [int(W*p) for p in [0.09, 0.20, 0.48, 0.62, 0.73, 0.83]]
                y       = int(H * 0.26)
                for h, x in zip(headers, cols):
                    lbl = f_small.render(h, True, C_ACCENT)
                    screen.blit(lbl, (x, y))
                pygame.draw.line(screen, C_GRAY, (70, y + 26), (W - 70, y + 26), 1)
                y += 40

                for rank, r in enumerate(records, 1):
                    row_col = C_YELLOW if r["name"].lower() == player_name.lower() else C_WHITE
                    passed  = r["percent"] >= PASSING_PERCENT
                    s_col   = C_GREEN if passed else C_RED
                    s_text  = T("passed") if passed else T("failed")
                    vals    = [str(rank), r["name"], str(r["score"]),
                               f"{r['percent']}%", f"{r['time']}s"]
                    for v, x in zip(vals, cols):
                        lbl = f_med.render(v, True, row_col)
                        screen.blit(lbl, (x, y))
                    s_lbl = f_small.render(s_text, True, s_col)
                    screen.blit(s_lbl, (cols[5], y + 4))
                    y += 44

            btn_back = Button(cx - 130, int(H*0.88), 260, 50, T("back"))
            btn_back.update(mx, my)
            btn_back.draw(screen, f_med, btn_img)
            for ev in events:
                if btn_back.clicked(ev):
                    play_click(); state = STATE_MENU

        # ══ SETTINGS ══════════════════════════════════════════════════════════
        elif state == STATE_SETTINGS:
            draw_centered(screen, f_title, T("settings_title"), int(H*0.12), C_ACCENT)

            row_y   = int(H * 0.24)
            row_gap = int(H * 0.11)
            lbl_x   = int(W * 0.10)
            btn_x   = int(W * 0.50)
            btn_w   = int(W * 0.30)
            btn_h   = 44

            ll = f_med.render(T("language"), True, C_WHITE)
            screen.blit(ll, (lbl_x, row_y + 8))
            lang_options = [("EN", "en"), ("UA", "ua"), ("PL", "pl")]
            lbx = btn_x
            for lbl_txt, lcode in lang_options:
                col  = C_GREEN if lang == lcode else C_ACCENT
                b    = Button(lbx, row_y, 90, btn_h, lbl_txt, color=col)
                b.update(mx, my)
                b.draw(screen, f_med, btn_img)
                for ev in events:
                    if b.clicked(ev):
                        play_click(); lang = lcode
                lbx += 100

            row_y += row_gap
            fl = f_med.render(T("fullscreen"), True, C_WHITE)
            screen.blit(fl, (lbl_x, row_y + 8))
            fs_txt = T("on") if fullscreen else T("off")
            fs_col = C_GREEN if fullscreen else C_GRAY
            b_fs   = Button(btn_x, row_y, btn_w // 2, btn_h, fs_txt, color=fs_col)
            b_fs.update(mx, my)
            b_fs.draw(screen, f_med, btn_img)
            for ev in events:
                if b_fs.clicked(ev):
                    play_click()
                    fullscreen = not fullscreen
                    make_screen()
                    slider_music = Slider(0, 0, 220, 8, music_vol)
                    slider_sfx   = Slider(0, 0, 220, 8, sfx_vol)

            row_y += row_gap
            ml = f_med.render(T("music"), True, C_WHITE)
            screen.blit(ml, (lbl_x, row_y + 4))
            slider_music.rect = pygame.Rect(btn_x, row_y + 10, 220, 8)
            for ev in events:
                slider_music.handle(ev)
            slider_music.draw(screen)
            music_vol = slider_music.value
            pygame.mixer.music.set_volume(music_vol)
            pct_lbl = f_small.render(f"{int(music_vol * 100)}%", True, C_GRAY)
            screen.blit(pct_lbl, (btn_x + 234, row_y + 2))

            row_y += row_gap
            sl = f_med.render(T("sfx"), True, C_WHITE)
            screen.blit(sl, (lbl_x, row_y + 4))
            slider_sfx.rect = pygame.Rect(btn_x, row_y + 10, 220, 8)
            for ev in events:
                slider_sfx.handle(ev)
            slider_sfx.draw(screen)
            sfx_vol = slider_sfx.value
            if click_sfx:
                click_sfx.set_volume(sfx_vol)
            pct_lbl2 = f_small.render(f"{int(sfx_vol * 100)}%", True, C_GRAY)
            screen.blit(pct_lbl2, (btn_x + 234, row_y + 2))

            if save_msg_t > 0:
                draw_centered(screen, f_med, T("saved"), int(H*0.88), C_GREEN)
                save_msg_t -= dt

            btn_back = Button(cx - 130, int(H*0.93), 260, 46, T("back"))
            btn_back.update(mx, my)
            btn_back.draw(screen, f_med, btn_img)
            for ev in events:
                if btn_back.clicked(ev):
                    play_click()
                    save_msg_t = 1.5
                    state = STATE_MENU

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
