from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/giving-tuesday"
CARDS = ASSETS / "photo-cards"
POSTER = Image.open(ASSETS / "giving-tuesday-social-post-clean-base.png").convert("RGBA")


def add_card(name, size, xy, angle=0):
    card = Image.open(CARDS / name).convert("RGBA")
    card = card.resize(size, Image.Resampling.LANCZOS)
    if angle:
        card = card.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    POSTER.alpha_composite(card, xy)


add_card("01-cehdr-kit-recipient.png", (339, 420), (16, 379), 6)
add_card("02-preparedness-kit-distribution.png", (342, 259), (380, 406))
add_card("03-lincoln-data-walk.png", (371, 390), (716, 423), -5)
add_card("04-audience-applause.png", (388, 223), (380, 661))

output = ASSETS / "giving-tuesday-social-post-v10.png"
POSTER.convert("RGB").save(output, optimize=True)
print(output)
