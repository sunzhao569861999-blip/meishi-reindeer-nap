import os, struct, zlib

W, H = 960, 720
buf = bytearray(W * H * 3)

def dot(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i+3] = bytes(c)

def box(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            dot(x, y, c)

def oval(cx, cy, rx, ry, c):
    for y in range(int(cy-ry), int(cy+ry)+1):
        for x in range(int(cx-rx), int(cx+rx)+1):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1:
                dot(x, y, c)

def disc(cx, cy, r, c):
    oval(cx, cy, r, r, c)

def stroke(x0, y0, x1, y1, w, c):
    n = max(abs(x1-x0), abs(y1-y0), 1)
    for i in range(n+1):
        disc(int(x0+(x1-x0)*i/n), int(y0+(y1-y0)*i/n), w, c)

def shape(pts, c):
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys)+1):
        xs = []
        for i in range(len(pts)):
            x0, y0 = pts[i]; x1, y1 = pts[(i+1) % len(pts)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(int(x0 + (y-y0)*(x1-x0)/(y1-y0)))
        xs.sort()
        for i in range(0, len(xs)-1, 2):
            for x in range(xs[i], xs[i+1]+1):
                dot(x, y, c)

# Christmas Eve night sky and snow
box(0, 0, W, 540, (30, 42, 84))
box(0, 540, W, H, (238, 244, 252))
oval(480, 760, 720, 230, (248, 251, 255))
disc(830, 110, 52, (250, 242, 198))
disc(806, 96, 46, (30, 42, 84))
stars = [(70,80),(160,150),(260,70),(380,120),(500,60),(610,140),(700,70),
         (90,260),(220,300),(660,250),(760,320),(420,220),(540,300)]
for sx, sy in stars:
    disc(sx, sy, 4, (255, 252, 220))
    stroke(sx-10, sy, sx+10, sy, 2, (200, 210, 240))
    stroke(sx, sy-10, sx, sy+10, 2, (200, 210, 240))
# pine trees with snow
for tx, th in [(80, 300), (180, 210), (880, 280)]:
    box(tx-10, 540-th//3, tx+10, 545, (90, 60, 40))
    for k in range(3):
        wdt = 90 - k*24
        top = 540 - th + k*th//3
        shape([(tx-wdt, top+th//3), (tx+wdt, top+th//3), (tx, top)], (34, 96, 66))
        shape([(tx-wdt//2, top+th//6), (tx+wdt//2, top+th//6), (tx, top)], (220, 236, 248))
# falling snowflakes
for sx, sy in [(140,420),(320,380),(560,420),(720,400),(860,470),(450,330),(240,480)]:
    disc(sx, sy, 6, (255,255,255))

# the sleigh, waiting, loaded with presents
stroke(600, 600, 920, 600, 7, (250, 205, 90))            # runner
stroke(920, 600, 950, 566, 7, (250, 205, 90))
stroke(660, 600, 660, 556, 8, (180, 130, 60))
stroke(860, 600, 860, 556, 8, (180, 130, 60))
shape([(620,470),(910,470),(880,560),(650,560)], (196, 44, 52))
box(620, 452, 910, 478, (250, 205, 90))
box(660, 380, 760, 460, (44, 140, 92))                    # presents
box(700, 380, 716, 460, (250, 205, 90)); box(660, 412, 760, 428, (250, 205, 90))
box(760, 400, 850, 460, (70, 110, 200))
box(796, 400, 812, 460, (240, 120, 140)); box(760, 422, 850, 438, (240, 120, 140))
box(700, 322, 780, 386, (240, 150, 50))
box(732, 322, 748, 386, (196, 44, 52)); box(700, 346, 780, 362, (196, 44, 52))
shape([(620,470),(560,420),(600,470)], (196, 44, 52))    # sleigh curl
disc(578, 438, 20, (250, 205, 90))

# harness straps trailing from the sleigh to the reindeer, half on
stroke(630, 500, 470, 520, 6, (120, 76, 44))
stroke(630, 530, 480, 566, 6, (120, 76, 44))

# reindeer fast asleep on its side in the snow, legs in the air
oval(360, 610, 210, 42, (210, 226, 244))                 # snow hollow shadow
oval(370, 552, 168, 92, (166, 112, 70))                  # body
oval(392, 576, 116, 60, (226, 196, 160))                 # belly
# legs sticking up, hooves twitching in a dream
for lx, bend in [(286, -40), (356, 30), (452, -30), (512, 44)]:
    stroke(lx, 500, lx+bend, 396, 24, (166, 112, 70))
    oval(lx+bend, 388, 30, 20, (70, 50, 44))
# tail
disc(216, 520, 34, (240, 228, 210))
# head resting on a snow pillow, antlers sprawled
oval(196, 600, 96, 40, (255, 255, 255))
stroke(180, 470, 96, 380, 11, (196, 164, 120))           # antlers
stroke(140, 424, 84, 424, 9, (196, 164, 120))
stroke(116, 400, 96, 340, 9, (196, 164, 120))
stroke(96, 380, 44, 356, 8, (196, 164, 120))
stroke(236, 462, 300, 372, 11, (196, 164, 120))
stroke(268, 418, 330, 408, 9, (196, 164, 120))
stroke(288, 392, 300, 332, 9, (196, 164, 120))
oval(212, 528, 92, 76, (178, 124, 80))                   # head
oval(150, 556, 52, 40, (232, 206, 172))                  # muzzle
disc(112, 544, 20, (214, 48, 56))                        # glowing red nose, dimmed by sleep
disc(106, 536, 6, (255, 170, 170))
oval(268, 470, 34, 20, (150, 100, 62))                   # ear flopped over
# closed happy eye, rosy cheek, little smile
stroke(196, 516, 232, 524, 6, (52, 38, 32))
stroke(196, 516, 204, 528, 5, (52, 38, 32))
stroke(232, 524, 240, 512, 5, (52, 38, 32))
disc(252, 552, 18, (240, 150, 140))
stroke(132, 578, 164, 586, 5, (52, 38, 32))
# half-on harness: collar crooked, bells, one strap dangling
shape([(286,478),(340,500),(316,596),(262,570)], (196, 44, 52))
for bx, by in [(306,516),(298,552),(292,584)]:
    disc(bx, by, 15, (250, 205, 90))
    disc(bx-4, by-4, 4, (255, 240, 180))
stroke(330, 560, 420, 610, 8, (120, 76, 44))             # loose strap in the snow
disc(428, 614, 14, (250, 205, 90))
# Santa hat slipped over one antler
shape([(150,452),(238,420),(196,360)], (214, 48, 56))
box(142, 438, 244, 462, (255,255,255))
disc(198, 356, 20, (255,255,255))
# dream bubbles: carrots and a warm stable
for bx, by, br in [(120,330,16),(86,282,24),(70,214,38)]:
    disc(bx, by, br, (240, 248, 255))
shape([(58,196),(84,196),(70,238)], (240, 130, 44))      # dream carrot
stroke(70, 196, 58, 176, 6, (60, 160, 84))
stroke(70, 196, 82, 176, 6, (60, 160, 84))
# breath puffs in the cold air
for bx, by, br in [(84,520,12),(56,500,16),(34,474,20)]:
    disc(bx, by, br, (226, 238, 250))

def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)

raw = b"".join(b"\x00" + bytes(buf[y*W*3:(y+1)*W*3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.png"), "wb") as f:
    f.write(png)
print("wrote entry.png", len(png), "bytes")
