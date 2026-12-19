from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np, os, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.join(ROOT, "project", "game")
GUI = os.path.join(GAME, "gui")
os.makedirs(GUI, exist_ok=True)
FONT_H = os.path.join(GAME, "fonts", "simhei.ttf")
FONT_K = os.path.join(GAME, "fonts", "simkai.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

def rounded(size, radius, fill, outline=None, width=1):
    im = Image.new("RGBA", size, (0,0,0,0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,size[0]-1,size[1]-1), radius=radius, fill=fill, outline=outline, width=width)
    return im

def paper(w, h, base=(243,232,216)):
    rng = np.random.default_rng(7)
    arr = np.zeros((h,w,3), dtype=np.float32)
    arr[...,0]=base[0]; arr[...,1]=base[1]; arr[...,2]=base[2]
    # subtle vertical light
    yy = np.linspace(0,1,h)[:,None,None]
    arr *= (0.96 + 0.08*(1-yy))
    # paper grain
    arr += rng.normal(0, 2.2, (h,w,1))
    # fibers
    for _ in range(180):
        x0,y0 = rng.integers(0,w), rng.integers(0,h)
        L = rng.integers(4,18); a = rng.uniform(0,math.pi)
        x1=int(x0+L*math.cos(a)); y1=int(y0+L*math.sin(a))
        c = rng.normal(0,3)
        ImageDraw.Draw(Image.fromarray(np.zeros((1,1,3),dtype=np.uint8)))
    arr=np.clip(arr,0,255).astype(np.uint8)
    im=Image.fromarray(arr,"RGB").convert("RGBA")
    # grid
    d=ImageDraw.Draw(im)
    for x in range(0,w,32):
        d.line([(x,0),(x,h)], fill=(120,90,70,12))
    for y in range(0,h,32):
        d.line([(0,y),(w,y)], fill=(120,90,70,12))
    return im

def add_tape(im, box, angle=0, color=(214,178,150,150)):
    w=box[2]-box[0]; h=box[3]-box[1]
    tape=Image.new("RGBA",(w,h),(0,0,0,0))
    d=ImageDraw.Draw(tape)
    d.rectangle((0,0,w,h), fill=color)
    # torn edges
    for x in range(w):
        yy = 3 if (x*7)%11==0 else 0
        d.line([(x,0),(x,2+yy)], fill=(0,0,0,0))
        d.line([(x,h-3),(x,h)], fill=(0,0,0,0))
    tape=tape.rotate(angle, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(tape,(box[0],box[1]))
    return im

def polaroid(photo, size, angle, caption=""):
    pw, ph = size
    border=16
    im=Image.new("RGBA",(pw+2*border, ph+2*border+34),(0,0,0,0))
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,im.width-1,im.height-1), fill=(252,247,238,255))
    photo=photo.convert("RGB").resize((pw,ph), Image.LANCZOS)
    im.paste(photo,(border,border))
    if caption:
        f=font(FONT_H, 18)
        d.text((border+4, ph+border+6), caption, font=f, fill=(90,70,60))
    # shadow
    sh=Image.new("RGBA",(im.width+40,im.height+40),(0,0,0,0))
    sd=ImageDraw.Draw(sh)
    sd.rectangle((20,20,im.width+8,im.height+8), fill=(0,0,0,90))
    sh=sh.filter(ImageFilter.GaussianBlur(10))
    out=Image.new("RGBA", sh.size,(0,0,0,0))
    out.alpha_composite(sh)
    out.alpha_composite(im,(14,12))
    return out.rotate(angle, expand=True, resample=Image.BICUBIC)

# ————— 主菜单 —————
mm = paper(1280,720)
d = ImageDraw.Draw(mm)
# decorative corner text
f_small = font(FONT_H, 14)
d.text((64, 50), "DA CHENG  HIGH  SCHOOL", font=font(FONT_H, 13), fill=(140,110,95,180))
d.text((64, 674), "201 班 · 2026  ·  MEMORY  BOOK", font=f_small, fill=(150,120,105,160))

# faint big 201 (subtle, behind the photos)
f_big = font(FONT_K, 220)
d.text((560, 360), "201", font=f_big, fill=(170,120,100,14))

# polaroids on right
def load_photo(rel):
    return Image.open(os.path.join(GAME, rel)).convert("RGB")
p1 = polaroid(load_photo("images/bg/bg_gate.jpg"), (340, 205), 4, "")
p2 = polaroid(load_photo("images/bg/bg_track.jpg"), (340, 205), -4, "")
p3 = polaroid(load_photo("images/bg/bg_bridge.jpg"), (340, 205), 5, "")
mm.alpha_composite(p1, (770, 48))
mm.alpha_composite(p2, (835, 262))
mm.alpha_composite(p3, (760, 462))

# tape
mm = add_tape(mm, (860, 40, 1020, 72), -6, (225,188,160,170))
mm = add_tape(mm, (820, 470, 980, 502), 8, (190,205,185,150))

# doodles
d = ImageDraw.Draw(mm)
# basketball
d.ellipse((650, 560, 730, 640), outline=(180,110,95,80), width=4)
d.arc((650, 560, 730, 640), 200, 340, fill=(180,110,95,80), width=3)
d.line([(690,560),(690,640)], fill=(180,110,95,80), width=3)
# little hearts
for (x,y,s) in [(620,470,14),(600,500,9),(660,440,7)]:
    d.arc((x,y,x+s,y+s), 180, 360, fill=(200,120,120,100), width=3)
    d.arc((x+s//2,y,x+s+s//2,y+s), 180, 360, fill=(200,120,120,100), width=3)
    d.line([(x,y+s//2),(x+s//2,y+s),(x+s,y+s//2)], fill=(200,120,120,100), width=3)

mm.convert("RGB").save(os.path.join(GUI,"main_menu.png"), quality=94)

# ————— 游戏菜单背景 —————
gm = mm.filter(ImageFilter.GaussianBlur(7))
gm = ImageEnhance.Brightness(gm).enhance(0.45)
overlay = Image.new("RGBA", gm.size, (20,12,10,120))
gm = Image.alpha_composite(gm, overlay)
gm.convert("RGB").save(os.path.join(GUI,"game_menu.png"), quality=92)

# ————— 对话框 —————
tb = Image.new("RGBA",(1280,190),(0,0,0,0))
d=ImageDraw.Draw(tb)
d.rounded_rectangle((0,8,1279,189), radius=26, fill=(28,19,16,238))
# top accent
d.rounded_rectangle((0,8,1279,16), radius=6, fill=(197,106,114,255))
d.line([(30,28),(1250,28)], fill=(240,216,196,26), width=1)
# paper noise
arr=np.array(tb).astype(np.int16)
rng=np.random.default_rng(3)
noise=rng.normal(0,2.0,(190,1280,1)).astype(np.int16)
arr[...,:3]=np.clip(arr[...,:3]+noise,0,255)
tb=Image.fromarray(arr.astype(np.uint8),"RGBA")
tb.save(os.path.join(GUI,"textbox.png"))

# namebox
nb=rounded((190,52),14,(197,106,114,255),(255,238,220,120),1)
nb.save(os.path.join(GUI,"namebox.png"))

# choice buttons
for name, fill, outline, bar in [
    ("choice_idle.png",(28,19,16,225),(240,216,196,40),(197,106,114,255)),
    ("choice_hover.png",(74,44,40,240),(255,214,194,150),(255,214,194,255)),
]:
    im=Image.new("RGBA",(760,62),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,759,61), radius=18, fill=fill, outline=outline, width=1)
    d.rounded_rectangle((0,8,5,53), radius=3, fill=bar)
    im.save(os.path.join(GUI,name))

# main menu hover
im=Image.new("RGBA",(300,48),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,299,47), radius=12, fill=(197,106,114,28))
d.rounded_rectangle((0,10,3,37), radius=2, fill=(197,106,114,180))
im.save(os.path.join(GUI,"mm_hover.png"))

# affection bg
im=rounded((300,50),16,(247,238,226,235),(120,80,65,40),1)
im.save(os.path.join(GUI,"aff_bg.png"))

# phone panel
im=Image.new("RGBA",(640,520),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,639,519), radius=26, fill=(248,240,229,252), outline=(120,80,65,60), width=1)
d.rounded_rectangle((0,0,639,70), radius=26, fill=(236,216,198,255))
d.rectangle((0,40,639,70), fill=(236,216,198,255))
d.line([(24,70),(616,70)], fill=(160,120,100,80), width=1)
im.save(os.path.join(GUI,"phone_bg.png"))

# bubbles
for name, fill, outline in [
    ("bubble_me.png",(214,166,156,235),(160,110,105,60)),
    ("bubble_them.png",(255,255,255,245),(150,120,100,50)),
]:
    im=Image.new("RGBA",(420,100),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,419,99), radius=20, fill=fill, outline=outline, width=1)
    im.save(os.path.join(GUI,name))

# stamp
im=Image.new("RGBA",(128,128),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle((6,6,121,121), radius=8, outline=(178,64,72,220), width=5)
d.rounded_rectangle((16,16,111,111), radius=4, outline=(178,64,72,120), width=1)
f=font(FONT_K,62)
bbox=d.textbbox((0,0),"夏",font=f)
d.text(((128-(bbox[2]-bbox[0]))/2-bbox[0],(128-(bbox[3]-bbox[1]))/2-bbox[1]-4),"夏",font=f,fill=(178,64,72,230))
im=im.rotate(-8,expand=False,resample=Image.BICUBIC)
im.save(os.path.join(GUI,"stamp.png"))

# window icon
im=Image.new("RGBA",(256,256),(0,0,0,0)); d=ImageDraw.Draw(im)
d.ellipse((8,8,247,247), fill=(247,238,226,255), outline=(197,106,114,255), width=6)
d.ellipse((48,48,208,208), fill=(214,120,85,255))
d.arc((48,48,208,208), 200, 340, fill=(80,40,30,255), width=6)
d.line([(128,48),(128,208)], fill=(80,40,30,255), width=6)
d.arc((70,30,186,226), 80, 100, fill=(80,40,30,255), width=6)
f=font(FONT_K,64)
d.text((96,172),"夏",font=f,fill=(255,244,230,255))
im.save(os.path.join(GUI,"window_icon.png"))

print("UI images done")
