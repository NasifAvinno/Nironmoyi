import numpy as np
from PIL import Image

def image_to_ascii(
    image: Image.Image,
    width: int = 180,
    chars: str = "@%#*+=-:. ",
    alpha_threshold: int = 100,
    character_aspect_correction: float = 0.50,
) -> str:
    """
    Convert an RGBA foreground image into ASCII text.

    Transparent pixels become spaces. Original visible pixels are sampled;
    this does not generate or redraw facial features.
    """
    if width < 10:
        raise ValueError("Width should be at least 10 characters.")

    if len(chars) < 2:
        raise ValueError("Provide at least two ASCII characters.")

    rgba = image.convert("RGBA")
    original_width, original_height = rgba.size

    height = max(
        1,
        int((original_height / original_width) * width
            * character_aspect_correction)
    )

    resized = rgba.resize((width, height), Image.Resampling.LANCZOS)

    rgb = np.asarray(resized.convert("RGB"))
    alpha = np.asarray(resized.getchannel("A"))

    # Standard grayscale luminance calculation.
    gray = (
        0.299 * rgb[:, :, 0]
        + 0.587 * rgb[:, :, 1]
        + 0.114 * rgb[:, :, 2]
    )

    output_rows = []
    last_index = len(chars) - 1

    for y in range(height):
        row = []

        for x in range(width):
            if alpha[y, x] < alpha_threshold:
                row.append(" ")
                continue

            # Dark pixels map to dense characters; bright pixels to spaces.
            index = int(round((gray[y, x] / 255) * last_index))
            row.append(chars[index])

        output_rows.append("".join(row).rstrip())

    # Remove completely empty lines at the top and bottom.
    while output_rows and not output_rows[0].strip():
        output_rows.pop(0)

    while output_rows and not output_rows[-1].strip():
        output_rows.pop()

    return "\n".join(output_rows)
