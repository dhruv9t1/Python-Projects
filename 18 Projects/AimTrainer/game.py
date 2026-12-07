import pygame
import math
import time
import random
import os
import json

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 900, 650
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Aim Trainer PRO - 100/10")

BG = (8, 15, 30)
BG2 = (12, 25, 50)
ACCENT = (0, 255, 170)
RED = (255, 60, 80)
WHITE = (255, 255, 255)
GREY = (160, 175, 195)
GOLD = (255, 215, 0)
BLUE = (0, 180, 255)

TOP_BAR_HEIGHT = 60
TARGET_PADDING = 40
LIVES = 3

FONT = pygame.font.SysFont("segoeui", 22, bold=True)
FONT_BIG = pygame.font.SysFont("segoeui", 48, bold=True)
FONT_TITLE = pygame.font.SysFont("segoeui", 64, bold=True)
FONT_SMALL = pygame.font.SysFont("segoeui", 16)

HIGH_SCORE_FILE = "aim_trainer_highscore.json"

def load_highscore():
    if os.path.exists(HIGH_SCORE_FILE):
        try:
            with open(HIGH_SCORE_FILE) as f:
                return json.load(f).get("best", 0)
        except:
            return 0
    return 0

def save_highscore(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        json.dump({"best": score}, f)

def beep(freq=800, dur=80):
    try:
        import numpy as np
        sr = 22050
        t = np.linspace(0, dur/1000, int(sr*dur/1000))
        wave = (np.sin(2*np.pi*freq*t) * 12000).astype(np.int16)
        sound = pygame.sndarray.make_sound(wave)
        sound.play()
    except:
        pass

class Particle:
    def __init__(self, x, y, color):
        self.x, self.y = x, y
        self.vx = random.uniform(-4, 4)
        self.vy = random.uniform(-4, 4)
        self.life = 30
        self.color = color
        self.size = random.randint(2, 5)
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
    def draw(self, win):
        if self.life > 0:
            alpha = max(0, int(255 * self.life / 30))
            pygame.draw.circle(win, self.color, (int(self.x), int(self.y)), self.size)

class Target:
    MAX_SIZE = 32
    GROWTH_RATE = 0.35
    def __init__(self, x, y, level):
        self.x, self.y = x, y
        self.size = 0
        self.grow = True

        self.max_size = max(18, self.MAX_SIZE - level * 1.5)
        self.speed = 0.35 + level * 0.05
    def update(self):
        if self.size + self.speed >= self.max_size:
            self.grow = False
        if self.grow:
            self.size += self.speed
        else:
            self.size -= self.speed
    def draw(self, win):
        if self.size <= 0:
            return

        pygame.draw.circle(win, (255, 60, 80), (self.x, self.y), int(self.size + 6), 2)
        pygame.draw.circle(win, RED, (self.x, self.y), int(self.size))
        pygame.draw.circle(win, WHITE, (self.x, self.y), int(self.size * 0.75))
        pygame.draw.circle(win, RED, (self.x, self.y), int(self.size * 0.5))
        pygame.draw.circle(win, GOLD, (self.x, self.y), int(self.size * 0.22))
    def collide(self, x, y):
        return math.hypot(self.x - x, self.y - y) <= self.size

def format_time(secs):
    return f"{int(secs//60):02d}:{int(secs%60):02d}"

def draw_bg(win):
    win.fill(BG)

    for x in range(0, WIDTH, 50):
        pygame.draw.line(win, (18, 35, 60), (x, TOP_BAR_HEIGHT), (x, HEIGHT), 1)
    for y in range(TOP_BAR_HEIGHT, HEIGHT, 50):
        pygame.draw.line(win, (18, 35, 60), (0, y), (WIDTH, y), 1)

def draw_top_bar(win, elapsed, hits, misses, combo, best_combo, score, level, best):
    pygame.draw.rect(win, (15, 30, 55), (0, 0, WIDTH, TOP_BAR_HEIGHT))
    pygame.draw.line(win, ACCENT, (0, TOP_BAR_HEIGHT), (WIDTH, TOP_BAR_HEIGHT), 2)
    items = [
        (f"⏱ {format_time(elapsed)}", 10),
        (f"🎯 Hits: {hits}", 140),
        (f"⭐ Score: {score}", 270),
        (f"🔥 Combo: {combo} (Best {best_combo})", 420),
        (f"LVL {level}", 660),
        (f"❤️ {LIVES-misses}", 750),
        (f"🏆 {best}", 820),
    ]
    for text, x in items:
        label = FONT_SMALL.render(text, True, WHITE)
        win.blit(label, (x, 20))

def draw_button(win, text, x, y, w, h, color, hover=False):
    mouse = pygame.mouse.get_pos()
    is_hover = x <= mouse[0] <= x+w and y <= mouse[1] <= y+h
    c = (min(255, color[0]+30), min(255, color[1]+30), min(255, color[2]+30)) if is_hover else color
    pygame.draw.rect(win, c, (x, y, w, h), border_radius=12)
    label = FONT.render(text, True, (10, 10, 20) if not hover else WHITE)
    win.blit(label, (x + w//2 - label.get_width()//2, y + h//2 - label.get_height()//2))
    return is_hover

def menu_screen():
    best = load_highscore()
    while True:
        draw_bg(WINDOW)
        title = FONT_TITLE.render("AIM TRAINER", True, ACCENT)
        WINDOW.blit(title, (WIDTH//2 - title.get_width()//2, 90))
        sub = FONT.render("PRO  •  Train Like a Pro Gamer", True, GREY)
        WINDOW.blit(sub, (WIDTH//2 - sub.get_width()//2, 180))
        best_label = FONT.render(f"🏆 Best Score: {best}", True, GOLD)
        WINDOW.blit(best_label, (WIDTH//2 - best_label.get_width()//2, 230))

        info = [
            "• Click targets before they shrink",
            "• Combo = +Bonus Points  •  Miss = Lose Life",
            "• Level up every 10 hits  •  SPACE = Pause",
            "• Press ENTER to Start"
        ]
        for i, line in enumerate(info):
            l = FONT_SMALL.render(line, True, WHITE)
            WINDOW.blit(l, (WIDTH//2 - l.get_width()//2, 300 + i*30))

        play_hover = draw_button(WINDOW, "▶  PLAY", WIDTH//2-100, 470, 200, 55, ACCENT)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                return
            if event.type == pygame.MOUSEBUTTONDOWN and play_hover:
                beep(900, 80)
                return

def end_screen(elapsed, hits, clicks, score, best_combo, level):
    best = load_highscore()
    is_new_best = score > best
    if is_new_best:
        save_highscore(score)
        best = score
    accuracy = round(hits / clicks * 100, 1) if clicks > 0 else 0
    speed = round(hits / elapsed, 2) if elapsed > 0 else 0

    if accuracy >= 90 and speed >= 2: rank = "S - GOD AIM 🔥"
    elif accuracy >= 80: rank = "A - PRO"
    elif accuracy >= 60: rank = "B - GOOD"
    elif accuracy >= 40: rank = "C - OK"
    else: rank = "D - KEEP PRACTICING"

    while True:
        draw_bg(WINDOW)
        t = FONT_BIG.render("GAME OVER", True, RED)
        WINDOW.blit(t, (WIDTH//2 - t.get_width()//2, 60))
        if is_new_best:
            nb = FONT.render("🎉 NEW HIGH SCORE!", True, GOLD)
            WINDOW.blit(nb, (WIDTH//2 - nb.get_width()//2, 130))
        stats = [
            f"Final Score: {score}",
            f"Hits: {hits}  |  Clicks: {clicks}  |  Accuracy: {accuracy}%",
            f"Speed: {speed} targets/sec  |  Best Combo: {best_combo}  |  Level: {level}",
            f"Rank: {rank}  |  Best Ever: {best}",
        ]
        for i, s in enumerate(stats):
            l = FONT.render(s, True, WHITE)
            WINDOW.blit(l, (WIDTH//2 - l.get_width()//2, 190 + i*45))
        again = draw_button(WINDOW, "↻  PLAY AGAIN", WIDTH//2-220, 410, 200, 55, ACCENT)
        quit_b = draw_button(WINDOW, "✕  QUIT", WIDTH//2+20, 410, 200, 55, RED)
        hint = FONT_SMALL.render("Press R to Restart  •  Q to Quit", True, GREY)
        WINDOW.blit(hint, (WIDTH//2 - hint.get_width()//2, 500))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    pygame.quit()
                    exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if again:
                    return True
                if quit_b:
                    pygame.quit()
                    exit()

def main():
    while True:
        menu_screen()

        targets, particles = [], []
        clock = pygame.time.Clock()
        hits = clicks = misses = combo = best_combo = score = 0
        level = 1
        start_time = time.time()
        paused = False
        pause_start = 0
        TARGET_EVENT = pygame.USEREVENT
        pygame.time.set_timer(TARGET_EVENT, 500)
        run = True
        shake = 0

        while run:
            clock.tick(60)
            elapsed = time.time() - start_time
            if hits >= level * 10:
                level += 1
                beep(1200, 120)

            pygame.time.set_timer(TARGET_EVENT, max(220, 500 - level*35))

            click = False
            mouse_pos = pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    paused = not paused
                    if paused:
                        pause_start = time.time()
                    else:
                        start_time += time.time() - pause_start
                if paused:
                    continue
                if event.type == TARGET_EVENT:
                    x = random.randint(TARGET_PADDING, WIDTH-TARGET_PADDING)
                    y = random.randint(TARGET_PADDING+TOP_BAR_HEIGHT, HEIGHT-TARGET_PADDING)
                    targets.append(Target(x, y, level))
                if event.type == pygame.MOUSEBUTTONDOWN:
                    click = True
                    clicks += 1

            if paused:
                label = FONT_BIG.render("PAUSED - Press SPACE", True, WHITE)
                WINDOW.blit(label, (WIDTH//2 - label.get_width()//2, HEIGHT//2))
                pygame.display.update()
                continue

            hit_this_click = False
            for target in targets[:]:
                target.update()
                if target.size <= 0:
                    targets.remove(target)
                    misses += 1
                    combo = 0
                    shake = 8
                    beep(200, 100)
                elif click and target.collide(*mouse_pos):
                    targets.remove(target)
                    hits += 1
                    combo += 1
                    best_combo = max(best_combo, combo)
                    
                    score += 100 + combo * 10
                    hit_this_click = True
                    beep(1000 + combo*20, 60)
                    for _ in range(15):
                        particles.append(Particle(target.x, target.y, random.choice([RED, GOLD, WHITE, ACCENT])))

            if click and not hit_this_click:
                combo = 0
                beep(300, 60)

            for p in particles[:]:
                p.update()
                if p.life <= 0:
                    particles.remove(p)

            if misses >= LIVES:
                again = end_screen(elapsed, hits, clicks, score, best_combo, level)
                if again:
                    break
                else:
                    run = False
                    break

            draw_bg(WINDOW)
            for t in targets:
                t.draw(WINDOW)
            for p in particles:
                p.draw(WINDOW)
            
            if shake > 0:
                shake -= 1
            draw_top_bar(WINDOW, elapsed, hits, misses, combo, best_combo, score, level, load_highscore())
           
            mx, my = mouse_pos
            pygame.draw.circle(WINDOW, ACCENT, (mx, my), 12, 1)
            pygame.draw.line(WINDOW, ACCENT, (mx-18, my), (mx+18, my), 1)
            pygame.draw.line(WINDOW, ACCENT, (mx, my-18), (mx, my+18), 1)
            pygame.display.update()

if __name__ == "__main__":
    main()