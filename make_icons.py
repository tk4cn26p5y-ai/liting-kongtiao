from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
]

def font(size):
    for p in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()

def make(size, path, pad_ratio=0.0, rounded=True):
    S = size * 4  # supersample
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # 背景渐变（垂直）
    grad = Image.new("RGBA", (1, S))
    gd = ImageDraw.Draw(grad)
    top = (78, 145, 220)
    bot = (21, 78, 145)
    for y in range(S):
        t = y / max(1, S - 1)
        gd.point((0, y), (int(top[0] + (bot[0] - top[0]) * t),
                          int(top[1] + (bot[1] - top[1]) * t),
                          int(top[2] + (bot[2] - top[2]) * t), 255))
    grad = grad.resize((S, S))
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    r = int(S * 0.23) if rounded else 0
    md.rounded_rectangle([0, 0, S - 1, S - 1], radius=r, fill=255)
    img.paste(grad, (0, 0), mask)

    d = ImageDraw.Draw(img)
    inner = int(S * pad_ratio)
    cx, cy = S / 2, S / 2
    f1 = font(int(S * (0.46 - pad_ratio * 0.5)))
    t1 = "李"
    b1 = d.textbbox((0, 0), t1, font=f1)
    w1, h1 = b1[2] - b1[0], b1[3] - b1[1]
    d.text((cx - w1 / 2 - b1[0], cy - h1 / 2 - b1[1] - S * 0.05), t1, font=f1, fill=(255, 255, 255, 255))

    f2 = font(int(S * (0.13 - pad_ratio * 0.12)))
    t2 = "空调记账"
    b2 = d.textbbox((0, 0), t2, font=f2)
    w2 = b2[2] - b2[0]
    d.text((cx - w2 / 2 - b2[0], cy + S * 0.16), t2, font=f2, fill=(220, 236, 255, 255))

    img = img.resize((size, size), Image.LANCZOS)
    img.save(path)
    print("saved", path, size)

make(192, "icon-192.png")
make(512, "icon-512.png")
make(512, "icon-512-maskable.png", pad_ratio=0.12)
make(180, "apple-touch-icon.png")
