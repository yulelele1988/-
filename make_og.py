import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (17, 17, 19)          # 暗黑纯色
FG = (240, 240, 242)       # 主文字
SUB = (120, 122, 130)      # 副文字
LINE = (48, 50, 56)        # 细线

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "og.png")
os.makedirs(os.path.dirname(out), exist_ok=True)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msyh.ttc"

title = "男性婚姻高性价比指南"
size = 92
font = ImageFont.truetype(FONT_BOLD, size)
while d.textlength(title, font=font) > W - 200 and size > 40:
    size -= 2
    font = ImageFont.truetype(FONT_BOLD, size)

bbox = d.textbbox((0, 0), title, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
tx = (W - tw) / 2 - bbox[0]
ty = (H - th) / 2 - bbox[1] - 22
d.text((tx, ty), title, font=font, fill=FG)

# 标题下方短横线
lw = 88
ly = H / 2 + 58
d.line([(W / 2 - lw / 2, ly), (W / 2 + lw / 2, ly)], fill=LINE, width=3)

# 副标题
sub = "谈婚论嫁之前，先看清规则"
sfont = ImageFont.truetype(FONT_REG, 30)
sb = d.textbbox((0, 0), sub, font=sfont)
sw = sb[2] - sb[0]
d.text(((W - sw) / 2 - sb[0], ly + 34), sub, font=sfont, fill=SUB)

img.save(out, "PNG", optimize=True)
print("saved:", out, img.size, os.path.getsize(out), "bytes")
