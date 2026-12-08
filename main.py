
import pygame
import random
import math
import sys

pygame.init()

# ---------------- CONFIGURATION ----------------

WIDTH, HEIGHT = 1280, 720
GW, GH = 160, 90
SCALE = WIDTH // GW

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Christmas LED Matrix Animation")

clock = pygame.time.Clock()

BLACK = (5, 9, 15)
WHITE = (255, 255, 240)
RED = (255, 40, 55)
GOLD = (255, 235, 40)
SKIN = (255, 200, 135)
GREY = (100, 108, 130)
BROWN = (120, 80, 38)
DARK_BROWN = (85, 55, 25)
GREEN = (25, 160, 35)
DARK_GREEN = (15, 110, 25)
BLUE = (40, 130, 220)
YELLOW = (255, 255, 60)
ORANGE = (255, 180, 0)
PINK = (255, 120, 180)
CYAN = (0, 220, 255)
MAGENTA = (255, 50, 180)
LIME = (180, 255, 60)

# Low-resolution LED drawing surface
canvas = pygame.Surface((GW, GH))

# Snow particles
snow = [
    [random.randint(0, WIDTH), random.randint(0, HEIGHT),
     random.uniform(0.5, 2.0)]
    for _ in range(150)
]

# Background stars
stars = [
    [random.randint(0, WIDTH), random.randint(0, HEIGHT),
     random.uniform(0.5, 1.5), random.random() * 6.28]
    for _ in range(100)
]

santa_x = -35
speed = 0.35


# ---------------- DRAW SANTA ----------------

def draw_santa(surface, x, y):
    """Draw a more detailed Santa with sleigh"""

    # --- SLEIGH (drawn first, behind Santa) ---
    # Sleigh body - curved wooden shape
    pygame.draw.polygon(
        surface, DARK_BROWN,
        [(x-30, y+6), (x+16, y+6),
         (x+29, y+1), (x+32, y+8),
         (x+23, y+18), (x-24, y+18),
         (x-31, y+12)]
    )
    # Sleigh side panel detail
    pygame.draw.polygon(
        surface, BROWN,
        [(x-28, y+7), (x+14, y+7),
         (x+26, y+2), (x+28, y+7),
         (x+20, y+16), (x-22, y+16),
         (x-29, y+11)]
    )
    # Gold trim
    pygame.draw.lines(
        surface, GOLD, False,
        [(x-29, y+7), (x+14, y+7),
         (x+26, y+2), (x+29, y+7),
         (x+20, y+16), (x-22, y+16),
         (x-29, y+7)], 1
    )
    # Sleigh runners (metal)
    pygame.draw.lines(
        surface, (150, 150, 160), False,
        [(x-31, y+19), (x-36, y+22),
         (x+21, y+22), (x+28, y+18)], 2
    )
    # Runner brackets
    for bx in range(x-28, x+20, 10):
        pygame.draw.line(surface, (150, 150, 160), (bx, y+17), (bx, y+20), 1)
    # Decorative gold scrollwork
    pygame.draw.circle(surface, GOLD, (x+14, y+11), 2)
    pygame.draw.circle(surface, GOLD, (x-10, y+11), 2)
    pygame.draw.circle(surface, GOLD, (x-6, y+4), 1)

    # Gift boxes in sleigh - STACKED AND FULL
    gift_colors = [RED, GREEN, BLUE, GOLD, CYAN, MAGENTA, PINK, ORANGE, LIME, YELLOW]
    gift_positions = [
        # Bottom row
        (x-24, y+2, 8, 8), (x-15, y+2, 7, 8), (x-7, y+2, 8, 8), (x+2, y+2, 7, 8), (x+10, y+2, 8, 8),
        # Middle row
        (x-22, y-6, 7, 7), (x-14, y-6, 6, 7), (x-6, y-6, 7, 7), (x+2, y-6, 6, 7), (x+9, y-6, 7, 7),
        # Top row
        (x-19, y-13, 6, 6), (x-12, y-13, 5, 6), (x-5, y-13, 6, 6), (x+2, y-13, 5, 6),
        # Small topper
        (x-15, y-19, 4, 4), (x-10, y-19, 4, 4),
    ]

    for i, (gx, gy, gw, gh) in enumerate(gift_positions):
        color = gift_colors[i % len(gift_colors)]
        pygame.draw.rect(surface, color, (gx, gy, gw, gh))
        # Ribbon vertical
        ribbon_color = GOLD if color != GOLD else RED
        pygame.draw.line(surface, ribbon_color, (gx + gw//2, gy), (gx + gw//2, gy + gh), 1)
        # Ribbon horizontal
        pygame.draw.line(surface, ribbon_color, (gx, gy + gh//2), (gx + gw, gy + gh//2), 1)
        # Bow on top gifts
        if gy < y - 5:
            pygame.draw.circle(surface, ribbon_color, (gx + gw//2, gy - 1), 1)

    # --- SANTA BODY ---
    # Coat (red with white fur trim)
    pygame.draw.ellipse(surface, RED, (x-14, y-6, 28, 15))
    # Coat bottom fur trim
    pygame.draw.ellipse(surface, WHITE, (x-13, y+6, 26, 5))
    # Coat front opening
    pygame.draw.line(surface, (200, 40, 50), (x-2, y-5), (x-2, y+6), 2)
    # Belt
    pygame.draw.rect(surface, BLACK, (x-10, y+2, 20, 3))
    pygame.draw.rect(surface, GOLD, (x-1, y+1, 5, 5))
    pygame.draw.rect(surface, GOLD, (x, y+2, 3, 3))

    # Shoulders/arms
    pygame.draw.ellipse(surface, RED, (x-18, y-4, 10, 12))  # left arm
    pygame.draw.ellipse(surface, RED, (x+8, y-4, 10, 12))   # right arm
    # Gloves (white fur cuffs + black gloves)
    pygame.draw.ellipse(surface, WHITE, (x-19, y+5, 12, 4))
    pygame.draw.ellipse(surface, BLACK, (x-19, y+7, 10, 4))
    pygame.draw.ellipse(surface, WHITE, (x+7, y+5, 12, 4))
    pygame.draw.ellipse(surface, BLACK, (x+7, y+7, 10, 4))
    # Holding reins (right hand)
    pygame.draw.lines(surface, BROWN, False, [(x+15, y+8), (x+20, y-2)], 2)

    # Santa's face
    pygame.draw.circle(surface, SKIN, (x-2, y-14), 6)
    # Rosy cheeks
    pygame.draw.circle(surface, (255, 120, 100), (x-7, y-13), 2)
    pygame.draw.circle(surface, (255, 120, 100), (x+3, y-13), 2)
    # Eyes (closed/jolly)
    pygame.draw.arc(surface, BLACK, (x-6, y-16, 4, 4), 0, 3.14, 1)
    pygame.draw.arc(surface, BLACK, (x, y-16, 4, 4), 0, 3.14, 1)
    # Eyebrows
    pygame.draw.arc(surface, WHITE, (x-7, y-18, 5, 3), 3.14, 6.28, 1)
    pygame.draw.arc(surface, WHITE, (x-1, y-18, 5, 3), 3.14, 6.28, 1)
    # Nose
    pygame.draw.circle(surface, (255, 130, 110), (x-2, y-11), 2)
    # White beard (full)
    pygame.draw.ellipse(surface, WHITE, (x-10, y-9, 16, 14))
    # Mustache
    pygame.draw.ellipse(surface, WHITE, (x-7, y-10, 10, 4))

    # Santa's hat (more detailed)
    # Hat base (fur)
    pygame.draw.ellipse(surface, WHITE, (x-11, y-20, 18, 6))
    # Hat cone
    pygame.draw.polygon(surface, RED, [
        (x-9, y-19), (x-2, y-32), (x+7, y-19)
    ])
    # Hat tip fold
    pygame.draw.polygon(surface, (200, 40, 50), [
        (x+1, y-31), (x+5, y-25), (x-1, y-25)
    ])
    # Pom-pom
    pygame.draw.circle(surface, WHITE, (x+4, y-32), 3)
    # Hat side fur
    pygame.draw.ellipse(surface, WHITE, (x-10, y-22, 5, 8))
    pygame.draw.ellipse(surface, WHITE, (x+7, y-22, 5, 8))

    # Boots (visible below coat)
    pygame.draw.ellipse(surface, BLACK, (x-8, y+12, 6, 5))
    pygame.draw.ellipse(surface, BLACK, (x+2, y+12, 6, 5))
    # Boot tops (fur)
    pygame.draw.ellipse(surface, WHITE, (x-9, y+11, 8, 3))
    pygame.draw.ellipse(surface, WHITE, (x+1, y+11, 8, 3))


# ---------------- DRAW DEER ----------------

DEER_BROWN = (139, 105, 65)
DEER_DARK = (101, 67, 33)
DEER_SNOUT = (160, 120, 80)

def draw_deer(surface, x, y, t):
    """Draw a reindeer in front of the sleigh with prancing leg animation"""
    # Prancing gait: high knee lift, legs move in pairs (front/back alternate)
    gait_speed = 8.0
    phase = t * gait_speed

    # Front legs: high prancing motion
    front_lift = abs(math.sin(phase)) * 10  # 0-10 pixels up
    front_forward = math.sin(phase) * 3     # slight forward/back

    # Back legs: opposite phase
    back_lift = abs(math.sin(phase + 3.14)) * 10
    back_forward = math.sin(phase + 3.14) * 3

    # Body bobbing slightly with gait
    body_bob = abs(math.sin(phase * 2)) * 1.5

    # Deer body (with slight bob)
    pygame.draw.ellipse(surface, DEER_BROWN, (x-18, y+2 - body_bob, 22, 14))

    # Deer neck
    pygame.draw.line(surface, DEER_BROWN, (x-6, y+5 - body_bob), (x+2, y-8 - body_bob), 4)

    # Deer head
    pygame.draw.ellipse(surface, DEER_BROWN, (x+1, y-14 - body_bob, 10, 10))

    # Deer snout
    pygame.draw.ellipse(surface, DEER_SNOUT, (x+7, y-12 - body_bob, 5, 5))

    # Red nose (Rudolph!) - pulsing
    nose_glow = int(200 + 55 * math.sin(t * 10))
    pygame.draw.circle(surface, (nose_glow, 40, 55), (x+11, y-10 - body_bob), 2)

    # Deer eye
    pygame.draw.circle(surface, BLACK, (x+5, y-12 - body_bob), 1)

    # Antlers
    pygame.draw.lines(surface, DEER_DARK, False,
        [(x+3, y-16 - body_bob), (x-1, y-22 - body_bob), (x+1, y-20 - body_bob), (x-3, y-26 - body_bob)], 2)
    pygame.draw.lines(surface, DEER_DARK, False,
        [(x+6, y-16 - body_bob), (x+10, y-22 - body_bob), (x+8, y-20 - body_bob), (x+12, y-26 - body_bob)], 2)

    # Ears
    pygame.draw.polygon(surface, DEER_BROWN, [(x+3, y-16 - body_bob), (x+1, y-19 - body_bob), (x+5, y-17 - body_bob)])

    # Front legs - PRANCING (high knee lift)
    # Left front leg
    knee_x = x - 8 + front_forward
    knee_y = y + 12 - front_lift
    hoof_x = x - 10 + front_forward * 0.5
    hoof_y = y + 22 - front_lift * 0.3
    pygame.draw.lines(surface, DEER_DARK, False, [(x-8, y+12 - body_bob), (knee_x, knee_y), (hoof_x, hoof_y)], 2)

    # Right front leg (slightly offset)
    knee_x2 = x - 2 - front_forward
    knee_y2 = y + 12 - front_lift
    hoof_x2 = x - 4 - front_forward * 0.5
    hoof_y2 = y + 22 - front_lift * 0.3
    pygame.draw.lines(surface, DEER_DARK, False, [(x-2, y+12 - body_bob), (knee_x2, knee_y2), (hoof_x2, hoof_y2)], 2)

    # Back legs - PRANCING (opposite phase)
    # Left back leg
    knee_x3 = x + 8 - back_forward
    knee_y3 = y + 12 - back_lift
    hoof_x3 = x + 6 - back_forward * 0.5
    hoof_y3 = y + 22 - back_lift * 0.3
    pygame.draw.lines(surface, DEER_DARK, False, [(x+8, y+12 - body_bob), (knee_x3, knee_y3), (hoof_x3, hoof_y3)], 2)

    # Right back leg
    knee_x4 = x + 14 + back_forward
    knee_y4 = y + 12 - back_lift
    hoof_x4 = x + 12 + back_forward * 0.5
    hoof_y4 = y + 22 - back_lift * 0.3
    pygame.draw.lines(surface, DEER_DARK, False, [(x+14, y+12 - body_bob), (knee_x4, knee_y4), (hoof_x4, hoof_y4)], 2)

    # Tail (swishing)
    tail_swish = math.sin(t * 5) * 2
    pygame.draw.lines(surface, DEER_BROWN, False, [(x-18, y+8 - body_bob), (x-22 + tail_swish, y+10 - body_bob)], 2)

    # Harness
    pygame.draw.lines(surface, RED, False, [(x-6, y+8 - body_bob), (x+2, y+4 - body_bob), (x-6, y+2 - body_bob)], 2)
    pygame.draw.lines(surface, RED, False, [(x-6, y+4 - body_bob), (x-10, y+4 - body_bob)], 1)

    # Jingle bells on harness
    bell_y = y + 5 - body_bob + math.sin(t * 15) * 1
    pygame.draw.circle(surface, GOLD, (x-4, int(bell_y)), 1)
    pygame.draw.circle(surface, GOLD, (x-1, int(bell_y + 2)), 1)


# ---------------- DRAW HOUSE ----------------

def draw_house(surface, t):
    """Draw a cozy house with Christmas lights on the ground"""
    # House base (drawn in LED grid coordinates, ground level around y=70-85)
    hx, hy = 20, 70  # house position

    # House body
    pygame.draw.rect(surface, DARK_BROWN, (hx, hy, 35, 15))

    # Roof
    pygame.draw.polygon(surface, RED, [
        (hx - 3, hy), (hx + 17, hy - 8), (hx + 38, hy)
    ])

    # Roof snow cap
    pygame.draw.polygon(surface, WHITE, [
        (hx + 2, hy - 1), (hx + 17, hy - 7), (hx + 33, hy - 1)
    ])

    # Door
    pygame.draw.rect(surface, BROWN, (hx + 12, hy + 5, 6, 10))
    pygame.draw.circle(surface, GOLD, (hx + 16, hy + 10), 1)  # doorknob

    # Windows
    pygame.draw.rect(surface, YELLOW, (hx + 3, hy + 3, 5, 5))
    pygame.draw.rect(surface, YELLOW, (hx + 27, hy + 3, 5, 5))
    # Window cross
    pygame.draw.line(surface, DARK_BROWN, (hx + 5, hy + 3), (hx + 5, hy + 8), 1)
    pygame.draw.line(surface, DARK_BROWN, (hx + 3, hy + 5), (hx + 8, hy + 5), 1)
    pygame.draw.line(surface, DARK_BROWN, (hx + 29, hy + 3), (hx + 29, hy + 8), 1)
    pygame.draw.line(surface, DARK_BROWN, (hx + 27, hy + 5), (hx + 32, hy + 5), 1)

    # Chimney
    pygame.draw.rect(surface, DARK_BROWN, (hx + 28, hy - 6, 4, 8))
    # Smoke
    for i in range(3):
        smoke_y = hy - 8 - i * 3 + int(t * 20) % 6
        smoke_x = hx + 30 + math.sin(t * 3 + i) * 2
        pygame.draw.circle(surface, (100, 100, 100), (int(smoke_x), smoke_y), 1)

    # Christmas lights on roof edge - animated
    light_colors = [RED, GREEN, BLUE, YELLOW, ORANGE, PINK, WHITE]
    for i in range(12):
        lx = hx - 1 + i * 3
        ly = hy - 1 - int((i % 4) * 1.5)
        color_idx = int((t * 3 + i * 0.5) % len(light_colors))
        pygame.draw.circle(surface, light_colors[color_idx], (lx, ly), 1)

    # Lights around door
    for i in range(6):
        lx = hx + 10 + i * 1.5
        ly = hy + 1
        color_idx = int((t * 3 + i * 0.7) % len(light_colors))
        pygame.draw.circle(surface, light_colors[color_idx], (int(lx), ly), 1)
    for i in range(6):
        lx = hx + 10 + i * 1.5
        ly = hy + 14
        color_idx = int((t * 3 + i * 0.7 + 3) % len(light_colors))
        pygame.draw.circle(surface, light_colors[color_idx], (int(lx), ly), 1)

    # Second house (smaller, further right)
    hx2, hy2 = 95, 72
    pygame.draw.rect(surface, (80, 50, 25), (hx2, hy2, 25, 13))
    pygame.draw.polygon(surface, (180, 40, 40), [
        (hx2 - 2, hy2), (hx2 + 12, hy2 - 6), (hx2 + 27, hy2)
    ])
    pygame.draw.polygon(surface, WHITE, [
        (hx2 + 1, hy2 - 1), (hx2 + 12, hy2 - 5), (hx2 + 24, hy2 - 1)
    ])
    pygame.draw.rect(surface, YELLOW, (hx2 + 3, hy2 + 2, 4, 4))
    pygame.draw.rect(surface, YELLOW, (hx2 + 18, hy2 + 2, 4, 4))
    # Lights on second house
    for i in range(8):
        lx = hx2 - 1 + i * 3
        ly = hy2 - 1 - int((i % 3) * 1.5)
        color_idx = int((t * 3 + i * 0.6 + 5) % len(light_colors))
        pygame.draw.circle(surface, light_colors[color_idx], (lx, ly), 1)

    # Tree near house
    tree_x, tree_y = 60, 73
    pygame.draw.rect(surface, BROWN, (tree_x, tree_y, 3, 7))
    pygame.draw.polygon(surface, GREEN, [(tree_x - 4, tree_y + 2), (tree_x + 1, tree_y - 8), (tree_x + 7, tree_y + 2)])
    pygame.draw.polygon(surface, DARK_GREEN, [(tree_x - 3, tree_y - 1), (tree_x + 1, tree_y - 10), (tree_x + 6, tree_y - 1)])
    pygame.draw.polygon(surface, GREEN, [(tree_x - 2, tree_y - 4), (tree_x + 1, tree_y - 12), (tree_x + 4, tree_y - 4)])
    # Tree lights
    for i, (tx, ty) in enumerate([(tree_x, tree_y - 2), (tree_x - 2, tree_y - 5), (tree_x + 2, tree_y - 5), (tree_x, tree_y - 8), (tree_x + 1, tree_y - 10)]):
        color_idx = int((t * 2 + i) % len(light_colors))
        pygame.draw.circle(surface, light_colors[color_idx], (tx, ty), 1)


# ---------------- DRAW BACKGROUND ----------------

def draw_background(t):

    canvas.fill((4, 8, 14))

    # Moon
    pygame.draw.circle(
        canvas, WHITE, (105, 18), 11
    )

    # Dark moon shading
    pygame.draw.circle(
        canvas, (85, 88, 82), (108, 15), 5
    )

    # Snowy mountains
    pygame.draw.polygon(
        canvas, (40, 46, 60),
        [(0, 76), (18, 67), (30, 76),
         (48, 65), (65, 76), (85, 68),
         (105, 77), (125, 67),
         (145, 77), (160, 72),
         (160, 90), (0, 90)]
    )

    # House with Christmas lights
    draw_house(canvas, t)

    # Stars
    for sx, sy, radius, phase in stars:
        brightness = int(
            130 + 100 * math.sin(t * 2 + phase)
        )

        pygame.draw.circle(
            canvas,
            (brightness, brightness, brightness),
            (int(sx / SCALE), int(sy / SCALE)),
            1
        )


# ---------------- LED RENDERING ----------------

def render_leds():

    glow = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    for gx in range(GW):
        for gy in range(GH):

            color = canvas.get_at((gx, gy))

            if color.a == 0:
                continue

            px = gx * SCALE + SCALE // 2
            py = gy * SCALE + SCALE // 2

            # Outer glow
            pygame.draw.circle(
                glow,
                (*color[:3], 28),
                (px, py), 6
            )

            # LED light
            pygame.draw.circle(
                screen, color[:3],
                (px, py), 2
            )

    screen.blit(glow, (0, 0))


# ---------------- SNOW ----------------

def update_snow():

    for particle in snow:

        particle[1] += particle[2]
        particle[0] += math.sin(particle[1] * 0.02)

        if particle[1] > HEIGHT:
            particle[1] = 0
            particle[0] = random.randint(0, WIDTH)

        pygame.draw.circle(
            screen, (180, 190, 205),
            (int(particle[0]), int(particle[1])), 1
        )


# ---------------- MAIN LOOP ----------------

running = True
t = 0

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    t += 0.03

    # Background
    screen.fill(BLACK)
    draw_background(t)

    # Move Santa
    santa_x += speed

    if santa_x > GW + 35:
        santa_x = -35

    # Vertical bounce - synced to deer prancing gait
    gait_speed = 8.0
    bounce = abs(math.sin(t * gait_speed * 2)) * 2.5  # 0-2.5 pixel bounce

    # Draw deer on right side of sleigh (with time for animation)
    draw_deer(canvas, int(santa_x) + 55, 43 - int(bounce), t)

    draw_santa(canvas, int(santa_x), 43 - int(bounce))

    # Render LED dots
    render_leds()

    # Snowfall
    update_snow()

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
