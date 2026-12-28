import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (17, 17, 19)          # 暗黑纯色
FG = (240, 240, 242)       # 主文字
LINE = (48, 50, 56)        # 细线

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "og.png")
os.makedirs(os.path.dirname(out), exist_ok=True)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"

title = "男性婚姻高性价比指南"
size = 92
font = ImageFont.truetype(FONT_BOLD, size)
while d.textlength(title, font=font) > W - 200 and size > 40:
    size -= 2
    font = ImageFont.truetype(FONT_BOLD, size)

bbox = d.textbbox((0, 0), title, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]

# 标题 + 短横线作为一个整体垂直居中
lw = 88          # 短横线宽度
gap = 46         # 标题底边到横线的间距
block_h = th + gap
top = (H - block_h) / 2

tx = (W - tw) / 2 - bbox[0]
ty = top - bbox[1]
d.text((tx, ty), title, font=font, fill=FG)

ly = top + th + gap
d.line([(W / 2 - lw / 2, ly), (W / 2 + lw / 2, ly)], fill=LINE, width=3)

img.save(out, "PNG", optimize=True)
print("saved:", out, img.size, os.path.getsize(out), "bytes")
