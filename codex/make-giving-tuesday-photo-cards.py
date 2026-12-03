from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/giving-tuesday/photo-cards"
OUT.mkdir(parents=True, exist_ok=True)

SOURCES = [
    (
        "01-cehdr-kit-recipient.png",
        "/Users/rakmo33/Downloads/cehdr drive photos/261023 Export -UCI_R5II_Angel_261010-4848.jpg",
        (800, 1000),
        0.69,
        0.5,
    ),
    (
        "02-preparedness-kit-distribution.png",
        "/Users/rakmo33/Downloads/cehdr drive photos/261023 Export -UCI_R5II_Angel_261010-4635.jpg",
        (1000, 750),
        0.5,
        0.22,
    ),
    (
        "03-lincoln-data-walk.png",
        "/Users/rakmo33/Downloads/KDL-LA-Data-Walk-e1784668199601.png",
        (950, 1000),
        0.5,
        0.5,
    ),
    (
        "04-audience-applause.png",
        "/Users/rakmo33/Downloads/cehdr drive photos/261023 Export -UCI_R5II_Angel_261010-3763.jpg",
        (1100, 620),
        0.46,
        0.58,
    ),
]


def crop_to_ratio(image, width, height, x, y):
    ratio = width / height
    if image.width / image.height > ratio:
        crop_width = round(image.height * ratio)
        left = round((image.width - crop_width) * x)
        return image.crop((left, 0, left + crop_width, image.height))
    crop_height = round(image.width / ratio)
    top = round((image.height - crop_height) * y)
    return image.crop((0, top, image.width, top + crop_height))


for name, source, (width, height), x, y in SOURCES:
    image = Image.open(source).convert("RGB")
    image = crop_to_ratio(image, width, height, x, y)
    image = image.resize((width, height), Image.Resampling.LANCZOS)
    image = ImageEnhance.Brightness(image).enhance(1.10)
    border = 16
    canvas = Image.new("RGBA", (width + 2 * border, height + 2 * border))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, canvas.width - 1, canvas.height - 1), fill="#e7a91f")
    draw.rectangle((1, 1, canvas.width - 2, canvas.height - 2), outline="#ffdf62", width=3)
    draw.rectangle((5, 5, canvas.width - 6, canvas.height - 6), outline="#f5bd2e", width=border - 6)
    draw.rectangle((border - 2, border - 2, canvas.width - border + 1, canvas.height - border + 1), outline="#ffd64d", width=2)
    canvas.paste(image, (border, border))
    target = OUT / name
    canvas.save(target, optimize=True)
    print(target)
