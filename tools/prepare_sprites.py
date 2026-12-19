# Builds the game's sprites/CGs/avatars from a source art folder. Those source
# images (and the sprites derived from them) are NOT part of this repository:
# they were adapted from third-party material and are not redistributable.
# Point WORDSEEKER_SOURCE_DIR at your own folder (same file names) to regenerate.
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUT = os.environ.get("WORDSEEKER_SOURCE_DIR", os.path.join(ROOT, "assets", "来源素材"))
GAME = os.path.join(ROOT, "project", "game")
SPR = os.path.join(GAME, "images", "sprites")
CG = os.path.join(GAME, "images", "cg")
os.makedirs(SPR, exist_ok=True); os.makedirs(CG, exist_ok=True)

def shadowed(src, out, height, crop_bottom=0, sharpen=1.0):
    im = Image.open(src).convert("RGBA")
    if crop_bottom:
        im = im.crop((0, 0, im.width, im.height - crop_bottom))
    bbox = im.getbbox()
    if bbox: im = im.crop(bbox)
    w = int(im.width * height / im.height)
    im = im.resize((w, height), Image.LANCZOS)
    if sharpen != 1.0:
        im = ImageEnhance.Sharpness(im).enhance(sharpen)
    pad = 40
    canvas = Image.new("RGBA", (w + pad*2, height + pad*2), (0,0,0,0))
    alpha = im.split()[3]
    shadow = Image.new("RGBA", canvas.size, (0,0,0,0))
    shadow.paste((0,0,0,150), (pad+10, pad+12), alpha)
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    canvas.alpha_composite(shadow)
    canvas.alpha_composite(im, (pad, pad))
    bb = canvas.getbbox()
    if bb: canvas = canvas.crop(bb)
    canvas.save(os.path.join(SPR, out))
    print(out, canvas.size)

shadowed(os.path.join(CUT, "yuexin_dress.png"), "yuexin_dress.png", 480, sharpen=1.1)
shadowed(os.path.join(CUT, "yuexin_casual.png"), "yuexin_casual.png", 460, sharpen=1.1)
shadowed(os.path.join(CUT, "yuexin_sport.png"), "yuexin_sport.png", 420, sharpen=1.2)
shadowed(os.path.join(CUT, "yuexin_smile.png"), "yuexin_smile.png", 440, sharpen=1.05)
shadowed(os.path.join(CUT, "yuexin_medals.png"), "yuexin_medals.png", 430, sharpen=1.1)
shadowed(os.path.join(CUT, "yuexin_milk.png"), "yuexin_milk.png", 450, sharpen=1.05)
shadowed(os.path.join(CUT, "zihan_portrait.png"), "zihan_portrait.png", 360, sharpen=1.1)
shadowed(os.path.join(CUT, "zihan_body.png"), "zihan_body.png", 460, sharpen=1.2)
shadowed(os.path.join(CUT, "zihan_smile.png"), "zihan_smile.png", 400, sharpen=1.05)
shadowed(os.path.join(CUT, "zihan_think.png"), "zihan_think.png", 400, crop_bottom=65, sharpen=1.05)
shadowed(os.path.join(CUT, "zihan_pair.png"), "zihan_pair.png", 470, sharpen=1.05)
shadowed(os.path.join(CUT, "jiacheng_hoodie.png"), "jiacheng_hoodie.png", 460, crop_bottom=46, sharpen=1.1)
shadowed(os.path.join(CUT, "wenqi_close.png"), "wenqi_close.png", 450, sharpen=1.05)
shadowed(os.path.join(CUT, "wenqi_point.png"), "wenqi_point.png", 400, sharpen=1.2)
shadowed(os.path.join(CUT, "wenqi_goofy.png"), "wenqi_goofy.png", 460, crop_bottom=55, sharpen=1.05)
shadowed(os.path.join(CUT, "yunkai.png"), "yunkai.png", 460, sharpen=1.1)

# CGs
couple = Image.open(os.path.join(CUT, "62874d292e7a39f4f161f500bf7e95d0_cg.jpg")).convert("RGB")
couple = couple.resize((1280,720), Image.LANCZOS)
couple = ImageEnhance.Sharpness(couple).enhance(1.1)
couple.save(os.path.join(CG, "cg_couple.jpg"), quality=94)

yunkai = Image.open(os.path.join(CUT, "010.jpg")).convert("RGB")
yunkai = yunkai.resize((1280,720), Image.LANCZOS)
yunkai = ImageEnhance.Sharpness(yunkai).enhance(1.1)
yunkai.save(os.path.join(CG, "cg_yunkai.jpg"), quality=94)

# avatars
def avatar(src, box, out):
    im=Image.open(src).convert("RGB").crop(box)
    s=min(im.size); im=im.crop(((im.width-s)//2,(im.height-s)//2,(im.width+s)//2,(im.height+s)//2))
    im=im.resize((96,96), Image.LANCZOS)
    mask=Image.new("L",(96,96),0); d=ImageDraw.Draw(mask); d.ellipse((0,0,95,95),fill=255)
    outim=Image.new("RGBA",(104,104),(0,0,0,0)); d=ImageDraw.Draw(outim); d.ellipse((0,0,103,103),fill=(247,238,226,255))
    outim.paste(im,(4,4),mask)
    outim.save(os.path.join(GAME,"gui",out))
    print(out)

avatar(os.path.join(CUT, "001.png"), (140,110,290,260), "avatar_yuexin.png")
avatar(os.path.join(CUT, "004.png"), (200,60,460,320), "avatar_zihan.png")
print("sprites done")
