
import pygame
import speech_recognition as sr
from threading import Thread

# -------- Config --------
WIDTH, HEIGHT = 900, 560
BG_COLOR = (245, 248, 252)   # clean light background
CARD = (255, 255, 255)
CARD_BORDER = (225, 230, 240)
TEXT = (40, 45, 55)
ACCENT = (120, 170, 255)
FPS = 60

# Asset paths
ASSETS = "assets"
IMG_LAMP_ON = f"{ASSETS}/lamp_on.png"
IMG_LAMP_OFF = f"{ASSETS}/lamp_off.png"
IMG_FAN = f"{ASSETS}/fan.png"
IMG_WIN_OPEN = f"{ASSETS}/window_open.png"
IMG_WIN_CLOSED = f"{ASSETS}/window_closed.png"
SFX_DING = f"{ASSETS}/ding.wav"
SFX_CLICK = f"{ASSETS}/click.wav"

# -------- Init --------
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.setcaption = pygame.display.set_caption
pygame.display.setcaption("语音指令环境控制系统\n (请按 SPACE 说出语音指令，或使用L/F/W 快捷键)")
clock = pygame.time.Clock()

# Fonts
try:
    font_title = pygame.font.SysFont("Microsoft YaHei UI", 26)
    font_body = pygame.font.SysFont("Microsoft YaHei UI", 22)
except:
    font_title = pygame.font.SysFont(None, 26)
    font_body = pygame.font.SysFont(None, 22)

# Load images
lamp_on_img   = pygame.image.load(IMG_LAMP_ON).convert_alpha()
lamp_off_img  = pygame.image.load(IMG_LAMP_OFF).convert_alpha()
fan_img       = pygame.image.load(IMG_FAN).convert_alpha()
win_open_img  = pygame.image.load(IMG_WIN_OPEN).convert_alpha()
win_closed_img= pygame.image.load(IMG_WIN_CLOSED).convert_alpha()

# Scale and positions
lamp_pos = (120, 120)
fan_center = (450, 190)
window_pos = (700, 160)

# Sounds
sfx_ding = pygame.mixer.Sound(SFX_DING)
sfx_click = pygame.mixer.Sound(SFX_CLICK)

# States
lamp_on = False
fan_on = False
window_open = False
fan_angle = 0.0

# -------- Helpers --------
def play_on():
    try:
        sfx_ding.play()
    except: pass

def play_off():
    try:
        sfx_click.play()
    except: pass

def set_lamp(on: bool):
    global lamp_on
    if on != lamp_on:
        lamp_on = on
        (play_on if on else play_off)()

def set_fan(on: bool):
    global fan_on
    if on != fan_on:
        fan_on = on
        (play_on if on else play_off)()

def set_window(open_: bool):
    global window_open
    if open_ != window_open:
        window_open = open_
        (play_on if open_ else play_off)()

def status_text():
    return f"灯:{'开' if lamp_on else '关'} | 风扇:{'开' if fan_on else '关'} | 窗户:{'开' if window_open else '关'}"

def draw_card(rect, title):
    x,y,w,h = rect
    pygame.draw.rect(screen, CARD, rect, border_radius=16)
    pygame.draw.rect(screen, CARD_BORDER, rect, width=2, border_radius=16)
    title_surf = font_body.render(title, True, (100,110,120))
    screen.blit(title_surf, (x+16, y+10))

def draw_scene():
    global fan_angle
    screen.fill(BG_COLOR)

    # Title
    title = "智能家居语音控制系统 | 按 SPACE 开始语音识别 | L 灯, F 风扇, W 窗户"
    screen.blit(font_title.render(title, True, TEXT), (30, 20))

    # Cards layout
    lamp_rect   = (60,  80, 220, 260)
    fan_rect    = (340, 80, 220, 260)
    window_rect = (620, 80, 220, 260)

    # Draw cards
    draw_card(lamp_rect, "灯 Light")
    draw_card(fan_rect, "风扇 Fan")
    draw_card(window_rect, "窗户 Window")

    # Lamp
    lamp_img = lamp_on_img if lamp_on else lamp_off_img
    screen.blit(lamp_img, (lamp_rect[0]+30, lamp_rect[1]+60))

    # Fan
    cx = fan_rect[0] + fan_rect[2]//2
    cy = fan_rect[1] + 130
    center = (cx, cy)
    if fan_on:
        fan_angle = (fan_angle + 12.0) % 360.0
    rotated = pygame.transform.rotate(fan_img, fan_angle)
    rrect = rotated.get_rect(center=center)
    screen.blit(rotated, rrect.topleft)

    # Window
    win_img = win_open_img if window_open else win_closed_img
    screen.blit(win_img, (window_rect[0]+10, window_rect[1]+50))

    # Status bar
    pygame.draw.rect(screen, CARD, (30, 360, WIDTH-60, 160), border_radius=16)
    pygame.draw.rect(screen, CARD_BORDER, (30, 360, WIDTH-60, 160), width=2, border_radius=16)
    screen.blit(font_body.render("状态 Status", True, (100,110,120)), (46, 372))
    screen.blit(font_title.render(status_text(), True, TEXT), (46, 408))

def voice_thread():
    # Separate thread to avoid blocking UI
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # small noise adjustment for better robustness
        r.adjust_for_ambient_noise(source, duration=0.4)
        try:
            tip = "请说指令：打开灯/关闭灯/打开风扇/关闭风扇/打开窗户/关闭窗户"
            print(tip)
            audio = r.listen(source, timeout=5, phrase_time_limit=4)
            cmd = r.recognize_google(audio, language='zh-CN')
            print("识别结果:", cmd)
        except Exception as e:
            print("语音识别失败：", e)
            return
    # Decision
    text = cmd
    if "灯" in text:
        if "开" in text or "亮" in text:
            set_lamp(True)
        elif "关" in text or "灭" in text:
            set_lamp(False)
    elif "风扇" in text:
        if "开" in text:
            set_fan(True)
        elif "关" in text:
            set_fan(False)
    elif "窗" in text:
        if "开" in text:
            set_window(True)
        elif "关" in text:
            set_window(False)

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    Thread(target=voice_thread, daemon=True).start()
                elif event.key == pygame.K_l:
                    set_lamp(not lamp_on)
                elif event.key == pygame.K_f:
                    set_fan(not fan_on)
                elif event.key == pygame.K_w:
                    set_window(not window_open)

        draw_scene()
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
