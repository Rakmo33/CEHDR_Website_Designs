from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/giving-tuesday"
source = Image.open(ASSETS / "giving-tuesday-banner-text-free.png").convert("RGB")
band_top, band_bottom, added_height = 254, 459, 75
image = Image.new("RGB", (source.width, source.height + added_height), "#ffffff")
image.paste(source.crop((0, 0, source.width, band_top)), (0, 0))
image.paste(source.crop((0, band_top, source.width, band_bottom)).resize(
    (source.width, band_bottom - band_top + added_height), Image.Resampling.LANCZOS), (0, band_top))
image.paste(source.crop((0, band_bottom, source.width, source.height)),
            (0, band_bottom + added_height))
draw = ImageDraw.Draw(image)
navy = "#07366d"

tag = [(56, 352), (302, 352), (285, 395), (302, 438), (56, 438)]
draw.polygon(tag, fill=navy)
draw.line(tag + [tag[0]], fill="#f9d36b", width=4, joint="curve")
bold_font = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
tag_font = ImageFont.truetype(bold_font, 24)
draw.text((179, 378), "GIVING TUESDAY", font=tag_font, fill="#ffffff", anchor="mm")
draw.text((179, 410), "DECEMBER 1", font=tag_font, fill="#ffe6a1", anchor="mm")

draw.line((342, 356, 342, 434), fill="#d99410", width=3)
title_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", 38)
draw.text((367, 350), "What does a healthier community look like to you?",
          font=title_font, fill=navy, anchor="lm")

draw.line((1451, 356, 1451, 434), fill="#d99410", width=3)
action_box = (1471, 360, 1764, 430)
glow = Image.new("RGBA", image.size, (0, 0, 0, 0))
glow_draw = ImageDraw.Draw(glow)
glow_draw.rounded_rectangle((1467, 356, 1768, 434), radius=16, outline=(82, 240, 244, 225), width=9)
glow = glow.filter(ImageFilter.GaussianBlur(10))
image = Image.alpha_composite(image.convert("RGBA"), glow).convert("RGB")
draw = ImageDraw.Draw(image)
gradient = Image.new("RGB", image.size, (0, 0, 0))
gradient_draw = ImageDraw.Draw(gradient)
for y in range(action_box[1], action_box[3] + 1):
    t = (y - action_box[1]) / (action_box[3] - action_box[1])
    gradient_draw.line((action_box[0], y, action_box[2], y), fill=(int(19 - 17*t), int(146 - 51*t), int(155 - 53*t)))
mask = Image.new("L", image.size, 0)
ImageDraw.Draw(mask).rounded_rectangle(action_box, radius=12, fill=255)
image.paste(gradient, (0, 0), mask)
draw = ImageDraw.Draw(image)
draw.rounded_rectangle(action_box, radius=12, outline="#f9d36b", width=4)
shine = Image.new("RGBA", image.size, (0, 0, 0, 0))
shine_draw = ImageDraw.Draw(shine)
shine_draw.polygon([(1480, 366), (1596, 366), (1544, 390), (1477, 390)], fill=(255, 255, 255, 58))
shine_draw.polygon([(1660, 366), (1715, 366), (1665, 390), (1610, 390)], fill=(255, 255, 255, 24))
image = Image.alpha_composite(image.convert("RGBA"), shine).convert("RGB")
draw = ImageDraw.Draw(image)
action_font = ImageFont.truetype(bold_font, 25)
draw.text((1605, 396), "MAKE AN IMPACT", font=action_font, fill="#ffffff", anchor="mm")
draw.line((1726, 385, 1737, 396, 1726, 407), fill="#ffffff", width=4, joint="curve")

question_font = ImageFont.truetype(bold_font, 28)
draw.text((367, 399),
          "Clean air? Safe neighborhoods? Healthy longevity?",
          font=question_font, fill=navy, anchor="lm")
draw.text((367, 435),
          "Equitable access to resources? A voice in decisions that affect your health?",
          font=question_font, fill=navy, anchor="lm")

output = ASSETS / "giving-tuesday-banner-with-questions.png"
image.save(output, optimize=True)
print(output)
