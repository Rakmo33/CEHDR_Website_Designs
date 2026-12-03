from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/giving-tuesday"
source = Image.open(ASSETS / "giving-tuesday-banner-text-free.png").convert("RGB")
band_top, band_bottom, extra_height = 254, 459, 75
image = Image.new("RGB", (source.width, source.height + extra_height), "#ffffff")
image.paste(source.crop((0, 0, source.width, band_top)), (0, 0))
image.paste(source.crop((0, band_top, source.width, band_bottom)).resize(
    (source.width, band_bottom - band_top + extra_height), Image.Resampling.LANCZOS),
    (0, band_top))
image.paste(source.crop((0, band_bottom, source.width, source.height)),
            (0, band_bottom + extra_height))

navy = "#07366d"
font_path = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
draw = ImageDraw.Draw(image)
headline = ImageFont.truetype(font_path, 48)
draw.text((112, 341), "Research is an investment.", font=headline,
          fill=navy, anchor="lm")
draw.text((112, 395), "Healthier communities are the return.", font=headline,
          fill=navy, anchor="lm")

draw.line((1331, 336, 1331, 414), fill="#d99410", width=3)
action_box = (1351, 340, 1644, 410)
glow = Image.new("RGBA", image.size, (0, 0, 0, 0))
ImageDraw.Draw(glow).rounded_rectangle((1347, 336, 1648, 414), radius=16,
                                      outline=(82, 240, 244, 225), width=9)
image = Image.alpha_composite(image.convert("RGBA"),
                              glow.filter(ImageFilter.GaussianBlur(10))).convert("RGB")
gradient = Image.new("RGB", image.size, (0, 0, 0))
gradient_draw = ImageDraw.Draw(gradient)
for y in range(action_box[1], action_box[3] + 1):
    t = (y - action_box[1]) / (action_box[3] - action_box[1])
    gradient_draw.line((action_box[0], y, action_box[2], y),
                       fill=(int(19 - 17 * t), int(146 - 51 * t), int(155 - 53 * t)))
mask = Image.new("L", image.size, 0)
ImageDraw.Draw(mask).rounded_rectangle(action_box, radius=12, fill=255)
image.paste(gradient, (0, 0), mask)
draw = ImageDraw.Draw(image)
draw.rounded_rectangle(action_box, radius=12, outline="#f9d36b", width=4)
shine = Image.new("RGBA", image.size, (0, 0, 0, 0))
shine_draw = ImageDraw.Draw(shine)
shine_draw.polygon([(1360, 346), (1476, 346), (1424, 370), (1357, 370)],
                   fill=(255, 255, 255, 58))
shine_draw.polygon([(1540, 346), (1595, 346), (1545, 370), (1490, 370)],
                   fill=(255, 255, 255, 24))
image = Image.alpha_composite(image.convert("RGBA"), shine).convert("RGB")
draw = ImageDraw.Draw(image)
action_font = ImageFont.truetype(font_path, 25)
draw.text((1485, 376), "MAKE AN IMPACT", font=action_font,
          fill="#ffffff", anchor="mm")
draw.line((1606, 365, 1617, 376, 1606, 387), fill="#ffffff", width=4,
          joint="curve")

output = ASSETS / "investment-healthier-communities-banner.png"
image.save(output, optimize=True)
print(output)
