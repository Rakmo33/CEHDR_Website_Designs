from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/giving-tuesday"
CARDS = ASSETS / "photo-cards"
poster = Image.open(ASSETS / "giving-tuesday-social-post-clean-base.png").convert("RGBA")
previous = Image.open(ASSETS / "giving-tuesday-social-post-v12.png").convert("RGBA")

# Preserve the corrected headline letter and the existing giving badge.
for box in ((430, 210, 1122, 315), (430, 1238, 695, 1310)):
    poster.paste(previous.crop(box), box[:2])

# Rebuild the smooth blue subtitle background before replacing outdated wording.
for x in range(448, 1122):
    top = poster.getpixel((x, 315))
    bottom = poster.getpixel((x, 416))
    for y in range(318, 412):
        amount = (y - 315) / 101
        poster.putpixel((x, y), tuple(round(a * (1 - amount) + b * amount)
                                     for a, b in zip(top, bottom)))
subtitle = ImageDraw.Draw(poster)
subtitle_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 26)
for y, line in ((332, "Clean air? Safe neighborhoods? Healthy longevity?"),
                (362, "Equitable access to resources? A voice in decisions"),
                (392, "that affect your health?")):
    subtitle.text((790, y), line, font=subtitle_font, fill="#ffffff", anchor="mm")


def gold_card(photo, inner_size):
    width, height = inner_size
    border = 16
    photo = photo.resize(inner_size, Image.Resampling.LANCZOS)
    card = Image.new("RGBA", (width + border * 2, height + border * 2), "#e7a91f")
    draw = ImageDraw.Draw(card)
    draw.rectangle((1, 1, card.width - 2, card.height - 2), outline="#ffdf62", width=3)
    draw.rectangle((5, 5, card.width - 6, card.height - 6), outline="#f5bd2e", width=border - 6)
    card.paste(photo, (border, border))
    draw.rectangle((border - 2, border - 2, card.width - border + 1,
                    card.height - border + 1), outline="#ffd64d", width=2)
    return card


def add_label(card, lines, font_size=42, show_full_photo=False,
              label_height=None, photo_center_y=0.38, draw_text=True):
    border = 16
    height = label_height or (126 if len(lines) == 2 else 94)
    photo = card.crop((border, border, card.width - border, card.height - border))
    photo_area = (card.width - 2 * border, card.height - 2 * border - height)
    if show_full_photo:
        backdrop = ImageOps.fit(photo, photo_area, Image.Resampling.LANCZOS)
        fitted = backdrop.filter(ImageFilter.GaussianBlur(32))
        full_photo = ImageOps.contain(photo, photo_area, Image.Resampling.LANCZOS)
        fitted.paste(full_photo, ((photo_area[0] - full_photo.width) // 2,
                                  (photo_area[1] - full_photo.height) // 2))
    else:
        fitted = ImageOps.fit(photo, photo_area, Image.Resampling.LANCZOS,
                              centering=(0.5, photo_center_y))
    labeled = Image.new("RGBA", card.size, "#e7a91f")
    draw = ImageDraw.Draw(labeled)
    draw.rectangle((1, 1, card.width - 2, card.height - 2), outline="#ffdf62", width=3)
    draw.rectangle((border, border, card.width - border, card.height - border), fill="#07366d")
    labeled.paste(fitted, (border, border))
    top = card.height - border - height
    draw.rounded_rectangle((border + 7, top + 5, card.width - border - 7,
                            card.height - border - 5), radius=29,
                           fill="#013ba9", outline="#ffd64d", width=4)
    draw.rectangle((border - 2, border - 2, card.width - border + 1,
                    card.height - border + 1), outline="#ffd64d", width=2)
    if draw_text:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", font_size)
        center_y = top + height / 2
        spacing = font_size * 1.05
        for index, line in enumerate(lines):
            y = center_y + (index - (len(lines) - 1) / 2) * spacing
            draw.text((card.width / 2, y), line, font=font, fill="#ffffff", anchor="mm")
    return labeled


def place(card, size, xy, angle=0):
    card = card.resize(size, Image.Resampling.LANCZOS)
    if angle:
        card = card.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    poster.alpha_composite(card, xy)


audience = Image.open(ASSETS / "talk-show-audience-source.jpg").convert("RGB")
audience = audience.crop((0, 0, audience.width, 2150))
audience = audience.point(lambda value: round(255 * (value / 255) ** 0.68))
audience = ImageEnhance.Contrast(audience).enhance(1.11)
bright_audience = audience.point(lambda value: min(255, round(255 * (value / 255) ** 0.77 * 1.08)))
audience_mask = Image.new("L", (1, audience.height))
mask_pixels = audience_mask.load()
for y in range(audience.height):
    strength = max(0, min(210, round((y / audience.height - 0.38) / 0.52 * 210)))
    mask_pixels[0, y] = strength
audience_mask = audience_mask.resize(audience.size)
audience = Image.composite(bright_audience, audience, audience_mask)
audience = gold_card(audience, (1100, 620))
audience = add_label(audience, ("Participants at the", "If a Disaster Strikes? Talk Show"),
                     label_height=100, photo_center_y=0.72, draw_text=False)
audience = audience.resize((500, 240), Image.Resampling.LANCZOS)
audience_draw = ImageDraw.Draw(audience)
audience_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 15)
for y, line in ((206, "Participants at the"),
                (220, "If a Disaster Strikes? Talk Show")):
    audience_draw.text((250, y), line, font=audience_font, fill="#ffffff", anchor="mm")
poster.alpha_composite(audience, (310, 660))

recipient = Image.open(CARDS / "01-cehdr-kit-recipient.png").convert("RGBA")
recipient = add_label(recipient, ("Participant with an", "Emergency Preparedness Kit"),
                      font_size=42)
place(recipient, (339, 420), (16, 379), 6)

volunteers = Image.open(CARDS / "02-preparedness-kit-distribution.png").convert("RGBA")
volunteers = add_label(volunteers, ("UCI Student Volunteers", "Distribute Preparedness Kits"),
                       font_size=48)
place(volunteers, (342, 259), (380, 406))

data_walk = Image.open("/Users/rakmo33/Downloads/KDL-LA-Data-Walk-e1784668199601.png").convert("RGB")
data_walk = data_walk.crop((285, 0, 884, 630))
data_walk = gold_card(data_walk, (950, 1000))
data_walk = add_label(data_walk, ("Community Data Walk",), font_size=47)
place(data_walk, (371, 390), (716, 423), -5)

output = ASSETS / "giving-tuesday-social-post-v13-labeled.png"
poster.convert("RGB").save(output, optimize=True)
print(output)
