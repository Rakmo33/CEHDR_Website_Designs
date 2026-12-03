from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/giving-tuesday"
source = Image.open(ASSETS / "giving-tuesday-social-post-title-free-base.png").convert("RGB")

font_path = "/System/Library/Fonts/Avenir Next.ttc"
draw = ImageDraw.Draw(source)
for text, size, y in [
    ("What does a healthier", 44, 218),
    ("community look like to you?", 42, 266),
]:
    font = ImageFont.truetype(font_path, size, index=8)
    x = 1088 - round(draw.textlength(text, font=font))
    draw.text((x + 1, y + 2), text, font=font, fill="#08234e")
    draw.text((x, y), text, font=font, fill="#ffca2e")

target = ASSETS / "giving-tuesday-social-post-v7.png"
source.save(target, optimize=True)
print(target)
