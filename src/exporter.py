from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def save_text(ascii_art: str, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ascii_art + "\n", encoding="utf-8")


def save_preview(
    ascii_art: str,
    output_path: Path,
    font_size: int = 8,
) -> None:

    from PIL import Image, ImageDraw, ImageFont

    lines = ascii_art.splitlines() or [""]

    try:
        font = ImageFont.truetype("DejaVuSansMono.ttf", font_size)
    except OSError:
        try:
            font = ImageFont.truetype("consola.ttf", font_size)
        except OSError:
            font = ImageFont.load_default()

    probe = Image.new("RGB", (1, 1))
    draw = ImageDraw.Draw(probe)

    bbox = draw.textbbox((0, 0), "M", font=font)

    char_width = bbox[2] - bbox[0]
    line_height = max(font_size, bbox[3] - bbox[1] + 2)

    max_columns = max(len(line) for line in lines)

    image_width = max_columns * char_width + 20
    image_height = len(lines) * line_height + 20

    # Create pure black background
    canvas = Image.new(
        "RGB",
        (image_width, image_height),
        (0, 0, 0)
    )

    draw = ImageDraw.Draw(canvas)

    # Draw white ASCII characters
    for i, line in enumerate(lines):
        draw.text(
            (10, 10 + i * line_height),
            line,
            fill=(255, 255, 255),
            font=font
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    canvas.save(output_path)

 

