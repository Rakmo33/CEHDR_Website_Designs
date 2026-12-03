from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/giving-tuesday"
poster = Image.open(ASSETS / "giving-tuesday-social-post-v10.png").convert("RGB")
background = Image.open(ASSETS / "giving-tuesday-social-post-title-free-base.png").convert("RGB")

# Replace only the slanted 't' in 'healthier' with the upright 't' from 'What'.
letter_box = (973, 222, 1000, 266)
clear_mask = Image.new("L", poster.size)
ImageDraw.Draw(clear_mask).rectangle(letter_box, fill=255)
clear_mask = clear_mask.filter(ImageFilter.GaussianBlur(1.2))
poster.paste(background, (0, 0), clear_mask)

donor = Image.open(ASSETS / "giving-tuesday-social-post-clean-base.png").convert("RGB")
donor_box = (687, 222, 710, 266)
letter = donor.crop(donor_box)
letter_mask = Image.new("L", letter.size)
ImageDraw.Draw(letter_mask).rectangle((2, 2, letter.width - 3, letter.height - 3), fill=255)
letter_mask = letter_mask.filter(ImageFilter.GaussianBlur(1.2))
poster.paste(letter, (975, 222), letter_mask)

draw = ImageDraw.Draw(poster)
badge = (440, 1243, 682, 1299)
draw.rounded_rectangle((444, 1247, 686, 1303), radius=8, fill="#05265a")
draw.rounded_rectangle(badge, radius=8, fill="#063a76", outline="#ffda58", width=3)
draw.line((456, 1248, 666, 1248), fill="#91b8df", width=1)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf", 25)
label = "GIVE TODAY!"
box = draw.textbbox((0, 0), label, font=font)
x = (badge[0] + badge[2] - (box[2] - box[0])) / 2
y = (badge[1] + badge[3] - (box[3] - box[1])) / 2 - box[1]
draw.text((x + 1, y + 1), label, font=font, fill="#031e4a")
draw.text((x, y), label, font=font, fill="#ffda58")

output = ASSETS / "giving-tuesday-social-post-v12.png"
poster.save(output, optimize=True)
print(output)
