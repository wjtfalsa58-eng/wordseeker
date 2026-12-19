from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np, os, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.join(ROOT, "project", "game")
OUT = os.path.join(GAME, "images", "bg")
os.makedirs(OUT, exist_ok=True)
W,H = 1280,720
FONT = os.path.join(GAME, "fonts", "simhei.ttf")
FONT_K = os.path.join(GAME, "fonts", "simkai.ttf")

def vgrad(w,h,top,bottom):
    t=np.array(top,dtype=np.float32); b=np.array(bottom,dtype=np.float32)
    a=np.linspace(0,1,h)[:,None,None]
    arr=t[None,None,:]*(1-a)+b[None,None,:]*a
    arr=np.repeat(arr,w,axis=1)
    return Image.fromarray(np.clip(arr,0,255).astype(np.uint8),"RGB").convert("RGBA")

def grain(im, sigma=2.6, seed=1):
    arr=np.array(im).astype(np.float32)
    rng=np.random.default_rng(seed)
    arr[...,:3]+=rng.normal(0,sigma,arr.shape[:2]+(1,))
    return Image.fromarray(np.clip(arr,0,255).astype(np.uint8),"RGBA")

def vignette(im, strength=0.35):
    arr=np.array(im).astype(np.float32)
    h,w=arr.shape[:2]
    yy,xx=np.mgrid[0:h,0:w]
    r=np.sqrt(((xx-w/2)/(w*0.6))**2+((yy-h/2)/(h*0.6))**2)
    v=np.clip(1-strength*np.clip(r-0.35,0,None)**1.5,0,1)[...,None]
    arr[...,:3]*=v
    return Image.fromarray(np.clip(arr,0,255).astype(np.uint8),"RGBA")

def soft(im, r=0.6):
    return im.filter(ImageFilter.GaussianBlur(r))

def text(d, xy, s, size=26, fill=(60,40,32), font_path=FONT, anchor=None):
    f=ImageFont.truetype(font_path,size)
    d.text(xy,s,font=f,fill=fill,anchor=anchor)

# ————————— 教室 —————————
def classroom():
    im=vgrad(W,H,(238,214,186),(214,178,146))
    d=ImageDraw.Draw(im)
    # back wall
    d.rectangle((0,0,W,470),fill=(232,207,178))
    d.rectangle((0,470,W,H),fill=(178,128,96))
    # floor perspective lines
    for x in range(-400,1700,120):
        d.line([(640,470),(x,H)],fill=(150,100,75,90),width=2)
    for y in range(500,720,45):
        d.line([(0,y),(W,y)],fill=(160,110,82,60),width=1)
    # windows left
    d.rectangle((40,90,360,440),fill=(250,240,220))
    for i in range(3):
        x=40+i*110
        d.rectangle((x,90,x+100,440),fill=(196,224,226))
        # sky
        sky=vgrad(96,340,(180,214,224),(240,224,190))
        im.paste(sky,(x+3,93))
        d.rectangle((x,90,x+100,440),outline=(250,244,230),width=7)
        d.line([(x,265),(x+100,265)],fill=(250,244,230),width=5)
        # trees
        d.ellipse((x-10,300,x+60,400),fill=(92,118,84))
        d.ellipse((x+40,280,x+120,390),fill=(78,104,72))
    # sunlight shafts
    beam=Image.new("RGBA",(W,H),(0,0,0,0)); bd=ImageDraw.Draw(beam)
    bd.polygon([(60,80),(300,80),(720,620),(420,700)],fill=(255,232,180,42))
    beam=soft(beam,18); im.alpha_composite(beam)
    # blackboard
    d.rectangle((500,110,1120,390),fill=(45,70,58))
    d.rectangle((488,98,1132,402),outline=(120,82,55),width=14)
    d.rectangle((500,110,1120,390),outline=(92,68,48),width=3)
    text(d,(540,145),"201 班 · 物化地",30,(225,232,215),FONT_K)
    text(d,(540,205),"距离学考还有 47 天",20,(190,205,185))
    d.line([(540,240),(760,240)],fill=(180,198,178,120),width=2)
    text(d,(820,150),"值日：陈子涵",18,(200,214,196))
    # posters
    d.rectangle((400,120,470,250),fill=(238,226,206),outline=(180,150,120))
    text(d,(410,135),"光荣榜",14,(140,90,70),FONT_K)
    # teacher desk
    d.rectangle((500,400,760,455),fill=(150,104,76))
    d.rectangle((500,455,760,470),fill=(110,76,58))
    # student desks rows
    def desk(x,y,s=1.0):
        w=int(120*s); h=int(44*s)
        d.rectangle((x,y,x+w,y+h),fill=(206,170,132))
        d.rectangle((x,y+h,x+w,y+h+10),fill=(160,120,90))
        # legs
        d.rectangle((x+8,y+h+10,x+16,y+h+80),fill=(120,88,68))
        d.rectangle((x+w-16,y+h+10,x+w-8,y+h+80),fill=(120,88,68))
        # books
        d.rectangle((x+12,y-10,x+58,y+2),fill=(244,238,224))
        d.rectangle((x+16,y-18,x+52,y-10),fill=(220,90,80))
    for row,(y,s) in enumerate([(470,1.15),(560,1.3),(650,1.45)]):
        for i in range(4):
            x=120+i*270-row*20
            desk(x,y,s)
    # chairs
    for i in range(4):
        x=170+i*270
        d.rectangle((x,600,x+90,610),fill=(140,100,76))
        d.rectangle((x+8,610,x+18,700),fill=(120,86,66))
        d.rectangle((x+70,610,x+80,700),fill=(120,86,66))
    # ceiling lights
    for x in [250,640,1030]:
        d.rectangle((x-60,20,x+60,30),fill=(250,246,230))
        d.polygon([(x-50,30),(x+50,30),(x+80,70),(x-80,70)],fill=(255,248,226,60))
    # fan
    d.ellipse((600,40,680,80),outline=(120,110,100),width=3)
    for a in [0,72,144,216,288]:
        d.line([(640,60),(640+50*math.cos(math.radians(a)),60+16*math.sin(math.radians(a)))],fill=(120,110,100),width=3)
    # warm overlay
    warm=Image.new("RGBA",(W,H),(255,160,90,26)); im.alpha_composite(warm)
    im=soft(im,0.4); im=grain(im,2.2,2); im=vignette(im,0.38)
    return im

# ————————— 篮球场 —————————
def court():
    im=vgrad(W,H,(246,196,160),(120,150,170))
    d=ImageDraw.Draw(im)
    # sky glow
    sun=Image.new("RGBA",(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sun)
    sd.ellipse((820,250,1100,400),fill=(255,220,160,90))
    sun=soft(sun,40); im.alpha_composite(sun)
    # distant trees
    for i in range(34):
        x=i*45-20; y=300+int(18*math.sin(i*0.9))
        d.ellipse((x,y-50,x+80,y+90),fill=(58,78,66))
    # ground
    d.rectangle((0,400,W,H),fill=(172,92,74))
    # court lines
    d.line([(0,470),(W,470)],fill=(238,226,210,180),width=5)
    d.line([(180,400),(60,720)],fill=(238,226,210,180),width=4)
    d.line([(1100,400),(1220,720)],fill=(238,226,210,180),width=4)
    d.arc((380,470,900,760),200,340,fill=(238,226,210,170),width=5)
    # fence
    for x in range(0,560,42):
        d.line([(x,260),(x,470)],fill=(90,96,98,150),width=3)
    for y in range(260,470,32):
        d.line([(0,y),(560,y)],fill=(90,96,98,110),width=2)
    d.line([(0,260),(560,260)],fill=(70,78,82,180),width=5)
    # hoop
    d.rectangle((980,180,1000,470),fill=(70,70,72))
    d.line([(1000,210),(1120,210)],fill=(70,70,72),width=10)
    d.rectangle((1040,160,1160,250),fill=(240,238,228),outline=(80,80,82),width=5)
    d.rectangle((1084,200,1118,236),outline=(200,90,60),width=3)
    d.ellipse((1068,230,1138,252),outline=(210,96,64),width=6)
    d.line([(1070,245),(1062,290)],fill=(220,220,215),width=2)
    d.line([(1136,245),(1144,290)],fill=(220,220,215),width=2)
    d.line([(1062,290),(1144,290)],fill=(220,220,215),width=2)
    # bench
    d.rectangle((80,390,310,405),fill=(140,96,70))
    d.rectangle((100,405,118,470),fill=(110,76,56))
    d.rectangle((272,405,290,470),fill=(110,76,56))
    # basketball
    d.ellipse((660,560,730,630),fill=(200,110,64),outline=(100,54,36),width=3)
    d.arc((660,560,730,630),200,340,fill=(100,54,36),width=3)
    d.line([(695,560),(695,630)],fill=(100,54,36),width=3)
    # long shadows
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); shd=ImageDraw.Draw(sh)
    shd.ellipse((950,460,1180,500),fill=(60,30,20,90))
    sh=soft(sh,10); im.alpha_composite(sh)
    warm=Image.new("RGBA",(W,H),(255,150,80,30)); im.alpha_composite(warm)
    im=soft(im,0.5); im=grain(im,2.4,4); im=vignette(im,0.4)
    return im

# ————————— 食堂 —————————
def canteen():
    im=vgrad(W,H,(238,214,180),(206,168,132))
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,430),fill=(232,204,168))
    d.rectangle((0,430,W,H),fill=(188,146,110))
    # windows right
    for i in range(3):
        x=760+i*160
        d.rectangle((x,80,x+140,390),fill=(198,224,226))
        sky=vgrad(134,300,(180,212,222),(242,226,192)); im.paste(sky,(x+4,84))
        d.rectangle((x,80,x+140,390),outline=(248,238,220),width=6)
        d.line([(x,235),(x+140,235)],fill=(248,238,220),width=4)
        d.ellipse((x-10,280,x+70,380),fill=(92,120,84))
    # light shafts
    beam=Image.new("RGBA",(W,H),(0,0,0,0)); bd=ImageDraw.Draw(beam)
    bd.polygon([(800,70),(1240,70),(1000,680),(560,680)],fill=(255,226,170,38))
    beam=soft(beam,20); im.alpha_composite(beam)
    # menu board
    d.rectangle((80,90,430,240),fill=(60,58,52),outline=(130,96,68),width=8)
    text(d,(105,112),"今日菜单",24,(240,226,200),FONT_K)
    text(d,(105,155),"番茄炒蛋   6 元",17,(220,210,190))
    text(d,(105,185),"糖醋排骨   12 元",17,(220,210,190))
    text(d,(105,215),"紫菜蛋花汤  3 元",17,(220,210,190))
    # tables rows
    def table(x,y,w,h):
        d.rectangle((x,y,x+w,y+h),fill=(206,164,120))
        d.rectangle((x,y+h,x+w,y+h+8),fill=(160,118,86))
        d.rectangle((x+10,y+h+8,x+22,y+h+70),fill=(120,88,64))
        d.rectangle((x+w-22,y+h+8,x+w-10,y+h+70),fill=(120,88,64))
        # tray
        d.rounded_rectangle((x+22,y-12,x+92,y+10),radius=5,fill=(238,230,212),outline=(170,140,110))
        d.ellipse((x+30,y-9,x+50,y+5),fill=(200,90,70))
        d.ellipse((x+56,y-9,x+76,y+5),fill=(220,190,110))
    for row in range(3):
        y=400+row*95
        for i in range(4):
            table(60+i*300-row*14, y, 240, 40)
    # chairs
    for i in range(4):
        x=90+i*300
        d.rectangle((x,510,x+100,520),fill=(150,108,78))
        d.rectangle((x+8,520,x+18,600),fill=(120,86,62))
        d.rectangle((x+82,520,x+92,600),fill=(120,86,62))
    # hanging lamps
    for x in [260,640,1020]:
        d.line([(x,0),(x,70)],fill=(100,90,80),width=2)
        d.polygon([(x-40,70),(x+40,70),(x+22,100),(x-22,100)],fill=(250,236,205))
        glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
        gd.ellipse((x-90,40,x+90,160),fill=(255,220,150,50)); glow=soft(glow,28); im.alpha_composite(glow)
    # steam
    steam=Image.new("RGBA",(W,H),(0,0,0,0)); sd=ImageDraw.Draw(steam)
    for x in [160,420,700,980]:
        sd.arc((x,330,x+70,430),200,340,fill=(255,255,255,40),width=10)
    steam=soft(steam,14); im.alpha_composite(steam)
    warm=Image.new("RGBA",(W,H),(255,170,90,30)); im.alpha_composite(warm)
    im=soft(im,0.5); im=grain(im,2.3,5); im=vignette(im,0.38)
    return im

# ————————— 面包坊 —————————
def bakery():
    im=vgrad(W,H,(246,226,206),(218,180,150))
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,420),fill=(244,224,202))
    d.rectangle((0,420,W,H),fill=(190,146,116))
    # wall tiles
    for y in range(80,420,40):
        d.line([(0,y),(W,y)],fill=(210,180,152,40),width=1)
    # window
    d.rectangle((820,80,1160,380),fill=(200,226,226))
    sky=vgrad(336,296,(180,214,222),(244,228,196)); im.paste(sky,(824,84))
    d.rectangle((820,80,1160,380),outline=(250,240,224),width=8)
    d.line([(990,80),(990,380)],fill=(250,240,224),width=6)
    # shelves left
    for row in range(3):
        y=130+row*90
        d.rectangle((70,y,520,y+12),fill=(150,104,74))
        for i in range(6):
            x=85+i*70
            d.ellipse((x,y-34,x+52,y+6),fill=(206,150,88))
            d.ellipse((x+6,y-44,x+46,y-14),fill=(226,178,116))
            d.arc((x+10,y-38,x+42,y-12),200,340,fill=(160,108,62),width=2)
    # hanging sign
    d.rectangle((560,90,760,180),fill=(80,60,48),outline=(210,170,130),width=6)
    text(d,(660,135),"面包坊",32,(246,226,196),FONT_K,anchor="mm")
    # counter
    d.rectangle((360,400,1220,470),fill=(170,120,90))
    d.rectangle((360,470,1220,500),fill=(120,84,64))
    # glass case
    d.rectangle((420,300,1180,400),fill=(230,240,238,90),outline=(250,246,232),width=4)
    for i in range(7):
        x=450+i*100
        d.ellipse((x,340,x+70,392),fill=(214,160,98))
        d.ellipse((x+8,330,x+62,376),fill=(236,190,128))
    # bread on counter
    for i in range(5):
        x=470+i*130
        d.ellipse((x,430,x+86,470),fill=(210,154,92))
        d.arc((x+10,432,x+76,468),200,340,fill=(160,106,60),width=2)
    # lamps
    for x in [300,700,1050]:
        d.line([(x,0),(x,60)],fill=(110,90,76),width=2)
        d.polygon([(x-34,60),(x+34,60),(x+18,88),(x-18,88)],fill=(252,238,210))
        glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
        gd.ellipse((x-80,30,x+80,140),fill=(255,220,150,50)); glow=soft(glow,26); im.alpha_composite(glow)
    # plant
    d.rectangle((1180,380,1230,450),fill=(150,100,80))
    for a in range(0,360,45):
        d.line([(1205,390),(1205+45*math.cos(math.radians(a)),390+55*math.sin(math.radians(a)))],fill=(80,110,76),width=6)
    warm=Image.new("RGBA",(W,H),(255,170,110,26)); im.alpha_composite(warm)
    im=soft(im,0.5); im=grain(im,2.2,6); im=vignette(im,0.36)
    return im

# ————————— 寝室楼下 —————————
def dorm():
    im=vgrad(W,H,(22,32,52),(56,62,78))
    d=ImageDraw.Draw(im)
    # moon glow
    moon=Image.new("RGBA",(W,H),(0,0,0,0)); md=ImageDraw.Draw(moon)
    md.ellipse((980,80,1100,200),fill=(240,238,210,140)); moon=soft(moon,30); im.alpha_composite(moon)
    # distant building
    d.rectangle((0,250,1280,720),fill=(32,38,50))
    # main dorm building
    d.rectangle((120,160,900,620),fill=(78,78,86))
    d.rectangle((120,160,900,210),fill=(64,64,72))
    # windows
    rng=np.random.default_rng(11)
    for row in range(4):
        for col in range(7):
            x=160+col*100; y=240+row*90
            lit=rng.random()<0.65
            d.rectangle((x,y,x+64,y+52),fill=(240,206,140) if lit else (48,54,62))
            d.rectangle((x,y,x+64,y+52),outline=(30,34,40),width=3)
            if lit:
                glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
                gd.rectangle((x-6,y-6,x+70,y+58),fill=(255,210,140,50)); glow=soft(glow,10); im.alpha_composite(glow)
    # entrance
    d.rectangle((420,470,600,620),fill=(44,46,52))
    d.rectangle((400,440,620,480),fill=(80,78,82))
    d.rectangle((480,510,540,620),fill=(240,210,150))
    text(d,(510,455),"寝室楼",20,(230,216,190),FONT_K,anchor="mm")
    # trees at the sides only
    for i in range(4):
        x=-60+i*90; y=590+int(18*math.sin(i))
        d.ellipse((x,y-70,x+120,y+90),fill=(18,26,30))
    for i in range(4):
        x=930+i*95; y=590+int(18*math.sin(i+1))
        d.ellipse((x,y-70,x+120,y+90),fill=(18,26,30))
    # street lamp
    d.line([(1030,360),(1030,620)],fill=(30,30,34),width=8)
    d.arc((990,300,1070,380),180,360,fill=(30,30,34),width=8)
    glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse((950,300,1110,460),fill=(255,200,120,80)); glow=soft(glow,30); im.alpha_composite(glow)
    d.ellipse((1006,330,1054,360),fill=(255,226,170))
    # bicycle
    d.ellipse((800,590,860,650),outline=(20,20,24),width=5)
    d.ellipse((900,590,960,650),outline=(20,20,24),width=5)
    d.line([(830,620),(880,560),(930,620)],fill=(20,20,24),width=4)
    d.line([(880,560),(920,560)],fill=(20,20,24),width=4)
    # ground
    d.rectangle((0,620,W,H),fill=(26,30,38))
    for y in range(640,720,26):
        d.line([(0,y),(W,y)],fill=(40,44,52),width=1)
    im=soft(im,0.6); im=ImageEnhance.Brightness(im).enhance(1.22); im=grain(im,2.6,7); im=vignette(im,0.4)
    return im

def bridge():
    im=vgrad(W,H,(238,206,176),(116,142,160))
    d=ImageDraw.Draw(im)
    # distant trees
    for i in range(9):
        x=i*150-60; y=300+int(16*math.sin(i))
        d.ellipse((x,y-60,x+180,y+110),fill=(70,88,74))
    # water
    d.rectangle((0,400,W,H),fill=(92,122,122))
    for y in range(420,720,18):
        d.line([(0,y),(W,y)],fill=(120,150,148,45),width=2)
    # bridge body
    stone=(168,164,154); stone_dark=(120,118,112); stone_light=(198,192,180)
    d.rectangle((230,330,1050,420),fill=stone)
    # arch opening
    d.pieslice((430,380,850,640),180,360,fill=(42,58,58))
    d.rectangle((430,510,850,640),fill=(42,58,58))
    # arch stones
    for a in range(180,361,18):
        x=640+210*math.cos(math.radians(a)); y=510+130*math.sin(math.radians(a))
        d.ellipse((x-5,y-5,x+5,y+5),fill=stone_light)
    # railings
    d.rectangle((230,300,1050,315),fill=stone_light)
    for x in range(250,1050,45):
        d.rectangle((x,315,x+12,345),fill=stone_light)
    # steps / path
    d.polygon([(0,640),(300,560),(420,640),(420,720),(0,720)],fill=(178,160,140))
    d.polygon([(1280,640),(980,560),(860,640),(860,720),(1280,720)],fill=(178,160,140))
    # willow branches left
    for i in range(7):
        x=40+i*38
        d.line([(x,0),(x+20,320)],fill=(52,78,58),width=4)
        for j in range(5):
            d.line([(x+20,80+j*45),(x-20+40*math.sin(j+i),150+j*45)],fill=(60,92,64),width=2)
    # warm lamp
    d.line([(1120,300),(1120,620)],fill=(60,56,52),width=7)
    d.ellipse((1088,280,1152,340),fill=(255,222,160))
    glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse((1040,250,1200,410),fill=(255,210,140,70)); glow=soft(glow,28); im.alpha_composite(glow)
    # reflection
    for y in range(430,620,20):
        d.line([(600-int((y-430)*0.4),y),(900+int((y-430)*0.4),y)],fill=(170,170,155,60),width=2)
    im=soft(im,0.6); im=grain(im,2.4,8); im=vignette(im,0.36)
    return im

for name, fn in [("bg_classroom",classroom),("bg_court",court),("bg_canteen",canteen),("bg_bakery",bakery),("bg_dorm",dorm),("bg_bridge",bridge)]:
    im=fn()
    im.convert("RGB").save(os.path.join(OUT,name+".jpg"),quality=93)
    print(name, im.size)

# night classroom from day classroom
im=Image.open(os.path.join(OUT,"bg_classroom.jpg")).convert("RGB")
arr=np.array(im).astype(np.float32)*0.52
arr[...,2]*=1.08; arr[...,0]*=0.92
im=Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
im.save(os.path.join(OUT,"bg_classroom_night.jpg"),quality=93)
print("bg_classroom_night")
