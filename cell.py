import pygame
import math
import sys
import random

pygame.init()
WIDTH, HEIGHT = 900, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animal Cell Simulator")

clock = pygame.time.Clock()

DARK_BLUE = (10, 10, 40)
WHITE = (255, 255, 255)
RED = (128, 0, 32)

timer = 0
organelles = [
    {"name": "Mitochondria", "desc": "Known as the powerhouse of the cell. Generates ATP through cellular respiration. Also plays a role in apoptosis (cell death).",
    "x": 300, "y": 260, "rx": 60, "ry": 32, "color": (200, 90, 40), "vx": 0.09, "vy": 0.08,
    "home": (300, 260), "range": 15, "type": "mitochondria"},

    {"name": "Golgi Apparatus", "desc": "Acts as the cell's post office by receiving proteins from the ER, modifying, sorting, and packaging them into vesicles for secretion.", 
     "x": 610, "y": 420, "rx": 58, "ry": 32, "color": (200, 160, 40), "vx": -0.06, "vy": 0.07,
     "home": (610, 420), "range": 12, "type": "golgi"},

    {"name": "Lysosome", "desc": "Membrane-bound organelles filled with digestive enzymes that break down waste materials, damaged organelles", 
     "x": 620, "y": 260, "rx": 28, "ry": 28, "color": (40, 160, 160), "vx": 0.09, "vy": -0.03,
     "home": (620, 260), "range": 12, "type": "lysosome"},

    {"name": "Lysosome", "desc": "Membrane-bound organelles filled with digestive enzymes that break down waste materials, damaged organelles", 
     "x": 250, "y": 430, "rx": 26, "ry": 26, "color": (40, 160, 160), "vx": -0.04, "vy": 0.08,
     "home": (250, 430), "range": 12, "type": "lysosome"},

    {"name": "Endoplasmic Reticulum", "desc": "RER studded with ribosomes transports proteins, while Smooth ER synthesizes lipids, and detoxifies harmful substances in the cell.", 
     "x": 480, "y": 520, "rx": 90, "ry": 45, "color": (180, 80, 60), "vx": -0.05, "vy": -0.05,
     "home": (480, 520), "range": 10, "type": "rough_er"},

    {"name": "Ribosome", "desc": "Tiny organelles found free in the cytoplasm or attached to the rough ER that synthesize proteins.", 
     "x": 580, "y": 300, "rx": 8, "ry": 8, "color": (180, 160, 60), "vx": -0.04, "vy": 0.08,
     "home": (580, 300), "range": 10, "type": "ribosome"},

    {"name": "Ribosome", "desc": "Tiny organelles found free in the cytoplasm or attached to the rough ER that synthesize proteins.", 
     "x": 350, "y": 480, "rx": 8, "ry": 8, "color": (180, 160, 60), "vx": 0.09, "vy": -0.03,
     "home": (350, 480), "range": 10, "type": "ribosome"},

    {"name": "Centrosome", "desc": "Found only in animal cells, these structures organize the mitotic spindle fibers during cell division.", 
     "x": 420, "y": 190, "rx": 20, "ry": 20, "color": (180, 130, 180), "vx": 0.06, "vy": -0.04,
     "home": (420, 190), "range": 10, "type": "centrosome"},

    {"name": "Vacuole", "desc": "Membrane-bound storage compartments in animal cells that temporarily hold water, nutrients, enzymes, or waste products.", 
     "x": 220, "y": 320, "rx": 32, "ry": 32, "color": (100, 160, 210), "vx": 0.07, "vy": 0.07,
     "home": (220, 320), "range": 10, "type": "vacuole"},
]

font = pygame.font.SysFont("arial", 13)
name_font = pygame.font.SysFont("arial", 16, bold=True)
desc_font = pygame.font.SysFont("arial", 14)
hint_font = pygame.font.SysFont("arial", 13)
div_font = pygame.font.SysFont("arial", 28, bold=True)

selected = None
dividing = False
div_progress = 0
running = True

cytoplasm_dots = [(random.randint(160, 740), random.randint(110, 590)) for _ in range(120)]
# Cytoplasm texture
cytoplasm_dots = []
while len(cytoplasm_dots) < 120:
    dx = random.randint(160, 740)
    dy = random.randint(110, 590)
    # Check if point is inside the cell ellipse
    cx, cy = 450, 350  # cell center
    if ((dx - cx)/290)**2 + ((dy - cy)/240)**2 < 0.75:
        cytoplasm_dots.append((dx, dy))
hex_points = []
hex_size = 40
for row in range(20):
    for col in range(25):
        hx = col * hex_size * 1.732
        hy = row * hex_size * 2
        if col % 2 == 1:
            hy += hex_size
        hex_points.append((int(hx), int(hy)))
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            clicked = None
            for o in organelles:
                dist = math.sqrt((mx - o["x"])**2 + (my - o["y"])**2)
                if dist < max(o["rx"], o["ry"]) + 5:
                    clicked = o
                    break
            selected = clicked
            nucleus_dist = math.sqrt((mx - 450)**2 + (my - 350)**2)
            if nucleus_dist < 90:
                selected = {"name": "Nucleus", "desc": "The control center of the cell that contains DNA, regulates gene expression, and directs all cellular activities."}
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                dividing = True
                div_progress = 0
            if event.key == pygame.K_r:
                dividing = False
                div_progress = 0

    screen.fill(DARK_BLUE)
    for hx, hy in hex_points:
        for angle in range(6):
            a1 = math.radians(angle * 60)
            a2 = math.radians((angle + 1) * 60)
            x1 = int(hx + hex_size * math.cos(a1))
            y1 = int(hy + hex_size * math.sin(a1))
            x2 = int(hx + hex_size * math.cos(a2))
            y2 = int(hy + hex_size * math.sin(a2))
            pygame.draw.line(screen, (39, 34, 79), (x1, y1), (x2, y2), 1)
    timer += 0.02
    if not dividing:
        
        pulse = math.sin(timer) * 9
        cell_rect = pygame.Rect(150 - pulse, 100 - pulse, 600 + pulse*2, 500 + pulse*2)
        for i in range(20, 0, -1):
            shade = int(i * 10)
            shade_color = (min(180 + shade, 230), min(210 + shade, 240), min(110 + shade, 160))
            s_pulse = pulse * (i / 20)
            s_rect = pygame.Rect(
                150 - s_pulse + (20 - i) * 8,
                100 - s_pulse + (20 - i) * 6,
                600 + s_pulse*2 - (20 - i) * 16,
                500 + s_pulse*2 - (20 - i) * 12
            )
            pygame.draw.ellipse(screen, shade_color, s_rect)
        # Border
        pygame.draw.ellipse(screen, (80, 140, 60), 
            pygame.Rect(150 - pulse, 100 - pulse, 600 + pulse*2, 500 + pulse*2), 4)

        for dx, dy in cytoplasm_dots:
            pygame.draw.circle(screen, (35, 101, 51), (dx, dy), 1.5)

        # Nucleus
        # Block out background first
        pygame.draw.circle(screen, (140, 160, 225), (450, 350), 96)
        # Outer glow ring
        pygame.draw.circle(screen, (80, 100, 190), (450, 350), 95)
        # Main nucleus body
        pygame.draw.circle(screen, (120, 150, 220), (450, 350), 90)
        # Chromatin
        for cx2, cy2 in [(420,320),(460,330),(430,360),(470,370),(440,300),(460,390),(410,350)]:
            pygame.draw.circle(screen, (60, 80, 180), (cx2, cy2), 6)
            pygame.draw.circle(screen, (50, 70, 160), (cx2+5, cy2+5), 4)
        # Double membrane
        pygame.draw.circle(screen, (60, 90, 180), (450, 350), 90, 3)
        pygame.draw.circle(screen, (90, 120, 200), (450, 350), 85, 1)
        # Nucleolus
        pygame.draw.circle(screen, (90, 60, 160), (450, 350), 28)
        pygame.draw.circle(screen, (110, 80, 180), (450, 350), 22)
        pygame.draw.circle(screen, (130, 100, 190), (450, 350), 14)


        for o in organelles:
            o["x"] += o["vx"]
            o["y"] += o["vy"]
            if abs(o["x"] - o["home"][0]) > o["range"]: o["vx"] *= -1
            if abs(o["y"] - o["home"][1]) > o["range"]: o["vy"] *= -1

            x, y, rx, ry = int(o["x"]), int(o["y"]), o["rx"], o["ry"]
            col = o["color"]
            rect = pygame.Rect(x - rx, y - ry, rx*2, ry*2)

            if o["type"] == "mitochondria":
                # Outer bean shape
                pygame.draw.ellipse(screen, (210, 95, 40), rect)
                pygame.draw.ellipse(screen, (240, 130, 60), rect, 3)
                # Inner fluid matrix
                matrix = pygame.Rect(x - rx + 9, y - ry + 7, rx*2 - 18, ry*2 - 14)
                pygame.draw.ellipse(screen, (160, 60, 25), matrix)
                # Cristae as zigzag lines across width
                for i in range(-1, 2):
                    cx1 = x - rx + 14
                    cx2 = x + rx - 14
                    cy = y + i * (ry // 2)
                    mid_x = (cx1 + cx2) // 2
                    pygame.draw.lines(screen, (230, 140, 70), False,
                        [(cx1, cy), (cx1 + 15, cy - 8), (mid_x - 10, cy + 8),
                        (mid_x + 10, cy - 8), (cx2 - 15, cy + 8), (cx2, cy)], 2)

            elif o["type"] == "golgi":
                # Proper stacked curved cisternae
                widths  = [rx*2, rx*2-8, rx*2-16, rx*2-24, rx*2-32]
                shades  = [(210,170,50),(200,160,45),(185,148,40),(170,136,35),(155,124,30)]
                for i in range(5):
                    w = widths[i]
                    oy = y - 20 + i * 10
                    arc_rect = pygame.Rect(x - w//2, oy, w, 18)
                    pygame.draw.ellipse(screen, shades[i], arc_rect)
                    pygame.draw.ellipse(screen, (230, 190, 80), arc_rect, 1)
                # Vesicles budding off
                for vx2, vy2 in [(x + rx + 6, y - 8),(x + rx + 14, y + 6),
                                (x - rx - 6, y - 4),(x - rx - 12, y + 8)]:
                    pygame.draw.circle(screen, (210, 170, 50), (vx2, vy2), 7)
                    pygame.draw.circle(screen, (230, 190, 80), (vx2, vy2), 7, 1)

            elif o["type"] == "lysosome":
                # Teal circle with inner membrane ring
                pygame.draw.circle(screen, (40, 150, 150), (x, y), rx)
                pygame.draw.circle(screen, (60, 180, 180), (x, y), rx, 2)
                pygame.draw.circle(screen, (30, 120, 120), (x, y), rx - 8)
                pygame.draw.circle(screen, (20, 100, 100), (x, y), rx - 8, 1)
                # Shine
                pygame.draw.circle(screen, (100, 210, 210), (x - rx//3, y - ry//3), rx//5)

            elif o["type"] == "rough_er":
                # Main RER body - left/top portion
                colors_er = [(190, 90, 65), (175, 75, 55), (160, 62, 45)]
                for layer in range(3):
                    lrx = rx - layer * 14
                    lry = ry - layer * 9
                    if lrx > 0 and lry > 0:
                        pygame.draw.ellipse(screen, colors_er[layer],
                            pygame.Rect(x - lrx, y - lry, lrx*2, lry*2), 4)
                        for j in range(-3, 4):
                            bx = x + j * (lrx // 4)
                            pygame.draw.circle(screen, colors_er[layer], (bx, y - lry), 4)
                            pygame.draw.circle(screen, colors_er[layer], (bx, y + lry), 4)
                # Ribosome dots on RER
                for i in range(16):
                    angle = i * math.pi / 8
                    rdx = int(x + math.cos(angle) * (rx + 5))
                    rdy = int(y + math.sin(angle) * (ry + 5))
                    pygame.draw.circle(screen, (210, 190, 80), (rdx, rdy), 4)

                # SER extending from the right end of RER - smooth, no ribosomes
                ser_x = x + rx + 10
                ser_y = y
                for layer in range(3):
                    ser_rx = 50 - layer * 12
                    ser_ry = 22 - layer * 5
                    if ser_rx > 0 and ser_ry > 0:
                        pygame.draw.ellipse(screen, (200, 120, 60),
                            pygame.Rect(ser_x - ser_rx, ser_y - ser_ry, ser_rx*2, ser_ry*2), 3)
                # Connecting tube between RER and SER
                pygame.draw.line(screen, (190, 100, 55),
                    (x + rx, y), (ser_x - 48, ser_y), 5)
                # SER label
                ser_label = font.render("Smooth ER", True, RED)
                screen.blit(ser_label, (ser_x - 30, ser_y + 25))
            

            elif o["type"] == "ribosome":
                pygame.draw.circle(screen, (190, 170, 60), (x, y), 7)
                pygame.draw.circle(screen, (210, 190, 80), (x + 5, y + 4), 5)

            elif o["type"] == "centrosome":
                pygame.draw.rect(screen, (180, 130, 180),
                    pygame.Rect(x - 16, y - 5, 32, 10), border_radius=5)
                pygame.draw.rect(screen, (160, 110, 160),
                    pygame.Rect(x - 5, y - 16, 10, 32), border_radius=5)
                pygame.draw.circle(screen, (210, 170, 210), (x, y), 4)

            elif o["type"] == "vacuole":
                pygame.draw.circle(screen, (90, 150, 200), (x, y), rx)
                pygame.draw.circle(screen, (110, 170, 220), (x, y), rx, 2)
                pygame.draw.circle(screen, (120, 180, 230), (x - rx//3, y - ry//3), rx//4)

            # Label
            label = font.render(o["name"], True, RED)
            screen.blit(label, (x - rx, y + ry + 3))
    if dividing:
        div_progress += 1

        # Phase 1 (0-80): cell stretches wide
        if div_progress < 80:
            stretch = div_progress * 0.4
            cell_rect = pygame.Rect(150 - stretch, 100 + stretch*0.5,
                                    600 + stretch*2, 500 - stretch)
            pygame.draw.ellipse(screen, (200, 180, 120), cell_rect)
            pygame.draw.ellipse(screen, (140, 100, 40), cell_rect, 4)

            # Nucleus stretches too
            pygame.draw.ellipse(screen, (120, 150, 220),
                pygame.Rect(420 - stretch//2, 320, 80 + int(stretch), 60), )
            pygame.draw.ellipse(screen, (60, 90, 180),
                pygame.Rect(420 - stretch//2, 320, 80 + int(stretch), 60), 3)

            # Organelles visible during stretch
            for o in organelles:
                o["x"] += o["vx"]
                o["y"] += o["vy"]
                if abs(o["x"] - o["home"][0]) > o["range"]: o["vx"] *= -1
                if abs(o["y"] - o["home"][1]) > o["range"]: o["vy"] *= -1
                pygame.draw.ellipse(screen, o["color"],
                    pygame.Rect(int(o["x"]) - o["rx"], int(o["y"]) - o["ry"],
                                o["rx"]*2, o["ry"]*2))

        # Phase 2 (80-160): pinching in the middle
        elif div_progress < 160:
            pinch = (div_progress - 80) * 1.5
            neck = max(4, int(80 - pinch))

            # Left lobe
            pygame.draw.ellipse(screen, (200, 180, 120), pygame.Rect(100, 130, 300, 440))
            pygame.draw.ellipse(screen, (140, 100, 40), pygame.Rect(100, 130, 300, 440), 4)
            # Right lobe
            pygame.draw.ellipse(screen, (200, 180, 120), pygame.Rect(500, 130, 300, 440))
            pygame.draw.ellipse(screen, (140, 100, 40), pygame.Rect(500, 130, 300, 440), 4)

            # Neck connecting them - narrows over time
            neck_rect = pygame.Rect(450 - neck//2, 180, neck, 340)
            pygame.draw.rect(screen, (200, 180, 120), neck_rect)
            pygame.draw.line(screen, (140, 100, 40),
                (450 - neck//2, 180), (450 - neck//2, 520), 2)
            pygame.draw.line(screen, (140, 100, 40),
                (450 + neck//2, 180), (450 + neck//2, 520), 2)

            # Left nucleus forming
            pygame.draw.circle(screen, (120, 150, 220), (250, 350), 55)
            pygame.draw.circle(screen, (60, 90, 180), (250, 350), 55, 3)
            pygame.draw.circle(screen, (90, 60, 160), (250, 350), 18)

            # Right nucleus forming
            pygame.draw.circle(screen, (120, 150, 220), (650, 350), 55)
            pygame.draw.circle(screen, (60, 90, 180), (650, 350), 55, 3)
            pygame.draw.circle(screen, (90, 60, 160), (650, 350), 18)

            # Organelles smoothly migrate to each side based on progress
            progress_ratio = (div_progress - 80) / 80  # 0 to 1
            for i, o in enumerate(organelles):
                o["x"] += o["vx"]
                o["y"] += o["vy"]
                if abs(o["x"] - o["home"][0]) > o["range"]: o["vx"] *= -1
                if abs(o["y"] - o["home"][1]) > o["range"]: o["vy"] *= -1
                
                if i < len(organelles)//2:
                    # Smoothly drift left
                    draw_x = int(o["x"] - (200 * progress_ratio))
                else:
                    # Smoothly drift right
                    draw_x = int(o["x"] + (200 * progress_ratio))
                
                pygame.draw.ellipse(screen, o["color"],
                    pygame.Rect(draw_x - o["rx"], int(o["y"]) - o["ry"], o["rx"]*2, o["ry"]*2))
        # Phase 3 (160+): two separate daughter cells
        else:
            pulse2 = math.sin(timer) * 3

            # Left daughter cell
            l_rect = pygame.Rect(80 - pulse2, 150 - pulse2, 280 + pulse2*2, 400 + pulse2*2)
            pygame.draw.ellipse(screen, (157, 194, 9), l_rect)
            pygame.draw.ellipse(screen, (48, 103, 84), l_rect, 4)
            pygame.draw.circle(screen, (140, 160, 225), (220, 350), 60)
            pygame.draw.circle(screen, (120, 150, 220), (220, 350), 58)
            pygame.draw.circle(screen, (60, 90, 180), (220, 350), 58, 3)
            pygame.draw.circle(screen, (90, 60, 160), (220, 350), 18)
            pygame.draw.circle(screen, (110, 80, 180), (220, 350), 12)

            # Right daughter cell
            r_rect = pygame.Rect(540 - pulse2, 150 - pulse2, 280 + pulse2*2, 400 + pulse2*2)
            pygame.draw.ellipse(screen, (157, 194, 9), r_rect)
            pygame.draw.ellipse(screen, (48, 103, 84), r_rect, 4)
            pygame.draw.circle(screen, (140, 160, 225), (680, 350), 60)
            pygame.draw.circle(screen, (120, 150, 220), (680, 350), 58)
            pygame.draw.circle(screen, (60, 90, 180), (680, 350), 58, 3)
            pygame.draw.circle(screen, (90, 60, 160), (680, 350), 18)
            pygame.draw.circle(screen, (110, 80, 180), (680, 350), 12)

            left_positions  = [(-60,-80),(55,50),(-45,85),(55,-50),(-65,55)]
            right_positions = [(-60,-80),(55,50),(-45,85),(55,-50),(-65,55)]

            for i, o in enumerate(organelles[:len(organelles)//2]):
                o["x"] += o["vx"]
                o["y"] += o["vy"]
                if abs(o["x"] - o["home"][0]) > o["range"]: o["vx"] *= -1
                if abs(o["y"] - o["home"][1]) > o["range"]: o["vy"] *= -1
                if i >= len(left_positions): break
                drift_x = (o["x"] - o["home"][0]) * 0.3
                drift_y = (o["y"] - o["home"][1]) * 0.3
                lx = int(220 + left_positions[i][0] + drift_x)
                ly = int(350 + left_positions[i][1] + drift_y)
                pygame.draw.ellipse(screen, o["color"],
                    pygame.Rect(lx - o["rx"]//2, ly - o["ry"]//2, o["rx"], o["ry"]))
                screen.blit(font.render(o["name"], True, RED),
                    (lx - o["rx"]//2, ly + o["ry"]//2 + 2))

            for i, o in enumerate(organelles[len(organelles)//2:]):
                o["x"] += o["vx"]
                o["y"] += o["vy"]
                if abs(o["x"] - o["home"][0]) > o["range"]: o["vx"] *= -1
                if abs(o["y"] - o["home"][1]) > o["range"]: o["vy"] *= -1
                if i >= len(right_positions): break
                drift_x = (o["x"] - o["home"][0]) * 0.3
                drift_y = (o["y"] - o["home"][1]) * 0.3
                rx2 = int(680 + right_positions[i][0] + drift_x)
                ry2 = int(350 + right_positions[i][1] + drift_y)
                pygame.draw.ellipse(screen, o["color"],
                    pygame.Rect(rx2 - o["rx"]//2, ry2 - o["ry"]//2, o["rx"], o["ry"]))
                screen.blit(font.render(o["name"], True, WHITE),
                    (rx2 - o["rx"]//2, ry2 + o["ry"]//2 + 2))

            msg = div_font.render("Division Complete! Press R to reset.", True, (255, 220, 100))
            screen.blit(msg, (200, 60))

    if selected:
        box_rect = pygame.Rect(20, 620, 860, 65)
        pygame.draw.rect(screen, (20, 20, 60), box_rect, border_radius=10)
        pygame.draw.rect(screen, (100, 100, 200), box_rect, 2, border_radius=10)
        screen.blit(name_font.render(selected["name"], True, (255, 220, 100)), (35, 628))
        screen.blit(desc_font.render(selected["desc"], True, WHITE), (35, 650))

    screen.blit(hint_font.render("Press D to divide  |  Press R to reset  |  Click organelles for info", True, (150, 150, 150)), (10, 10))
    print(len(cytoplasm_dots))
    pygame.display.flip()
    clock.tick(60)