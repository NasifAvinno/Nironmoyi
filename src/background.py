from pathlib import Path
from PIL import Image
from rembg import remove

def remove_background(image_path: Path) -> Image.Image:
    """
    Remove the photo background and return an RGBA image.
    The original image is not modified.
    """
    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    with Image.open(image_path) as image:
        image = image.convert("RGBA")
        result = remove(image)

    result = result.convert("RGBA")

    # Crop using the alpha channel only, so transparent margins are removed.
    alpha = result.getchannel("A")
    bbox = alpha.getbbox()

    if bbox:
        result = result.crop(bbox)

    return result
