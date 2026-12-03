from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "assets/giving-tuesday/giving-tuesday-social-post-v3.png"
OUTPUT = ROOT / "assets/giving-tuesday/giving-tuesday-social-post-v4.png"
DATA_WALK = Path("/Users/rakmo33/Downloads/KDL-LA-Data-Walk-e1784668199601.png")
KIT_RECIPIENT = Path(
    "/Users/rakmo33/Downloads/cehdr drive photos/"
    "261023 Export -UCI_R5II_Angel_261010-4848.jpg"
)
KIT_DISTRIBUTION = Path(
    "/Users/rakmo33/Downloads/cehdr drive photos/"
    "261023 Export -UCI_R5II_Angel_261010-4635.jpg"
)
AUDIENCE = Path(
    "/Users/rakmo33/Downloads/cehdr drive photos/"
    "261023 Export -UCI_R5II_Angel_261010-3763.jpg"
)


def cover(image, width, height, x=0.5, y=0.5):
    target_ratio = width / height
    ratio = image.width / image.height
    if ratio > target_ratio:
        crop_width = round(image.height * target_ratio)
        left = round((image.width - crop_width) * x)
        box = (left, 0, left + crop_width, image.height)
    else:
        crop_height = round(image.width / target_ratio)
        top = round((image.height - crop_height) * y)
        box = (0, top, image.width, top + crop_height)
    return image.crop(box).resize((width, height), Image.Resampling.LANCZOS)


def perspective_coefficients(destination, source):
    matrix = []
    values = []
    for (x, y), (u, v) in zip(destination, source):
        matrix.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        matrix.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        values.extend([u, v])
    return np.linalg.solve(np.array(matrix), np.array(values))


poster = Image.open(BASE).convert("RGB")


def place_photo(path, frame, crop_x=0.5, crop_y=0.5):
    photo = Image.open(path).convert("RGB")
    photo = cover(photo, 900, 900, x=crop_x, y=crop_y)
    source_corners = [(0, 0), (899, 0), (899, 899), (0, 899)]
    coefficients = perspective_coefficients(frame, source_corners)
    projected = photo.transform(
        poster.size,
        Image.Transform.PERSPECTIVE,
        coefficients,
        resample=Image.Resampling.BICUBIC,
    )
    mask = Image.new("L", poster.size)
    ImageDraw.Draw(mask).polygon(frame, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(0.5))
    poster.paste(projected, (0, 0), mask)


# Keep a small inset so none of the existing gold frame is painted over.
place_photo(KIT_RECIPIENT, [(24, 413), (355, 380), (381, 780), (70, 804)], crop_x=0.57)
place_photo(KIT_DISTRIBUTION, [(390, 416), (724, 416), (724, 661), (390, 661)], crop_y=0.51)
place_photo(DATA_WALK, [(758, 442), (1105, 470), (1066, 821), (747, 788)])

audience_frame = (388, 668, 768, 876)
audience = Image.open(AUDIENCE).convert("RGB")
audience = cover(audience, audience_frame[2] - audience_frame[0], audience_frame[3] - audience_frame[1], x=0.46, y=0.58)
poster.paste(audience, audience_frame)

poster.save(OUTPUT, optimize=True)
print(OUTPUT)
