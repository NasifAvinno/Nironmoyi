
from pathlib import Path

from src.background import remove_background
from src.converter import image_to_ascii
from src.exporter import save_text, save_preview
from src.animation import show_ascii_animation


ROOT = Path(__file__).resolve().parent

INPUT_IMAGE = ROOT / "input" / "portrait.webp"

OUTPUT_DIR = ROOT / "output"


def main():

    OUTPUT_DIR.mkdir(exist_ok=True)

    if not INPUT_IMAGE.exists():

        raise FileNotFoundError(
            f"Input image not found: {INPUT_IMAGE}\n"
            "Put your photo in the input folder and name it portrait.webp."
        )

    print("1/4 Removing the background...")

    foreground = remove_background(INPUT_IMAGE)

    transparent_path = OUTPUT_DIR / "people_no_background.png"

    foreground.save(transparent_path)

    print(f"Saved: {transparent_path}")


    print("2/4 Converting the people into ASCII...")

    ascii_art = image_to_ascii(
        foreground,
        width=180,
        chars="@%#*+=-:. ",
        alpha_threshold=100,
    )


    print("3/4 Saving the ASCII portrait...")

    text_path = OUTPUT_DIR / "ascii_portrait.txt"

    save_text(ascii_art, text_path)

    preview_path = OUTPUT_DIR / "ascii_portrait.png"

    save_preview(ascii_art, preview_path)

    print(f"ASCII text saved: {text_path}")
    print(f"PNG preview saved: {preview_path}")


    print("4/4 Starting ASCII animation...")

    print("Press ESC to close the animation window.")

    show_ascii_animation(
        ascii_art,
        screen_width=1200,
        screen_height=800,
        font_size=8,
        speed=3.0,
    )


if __name__ == "__main__":

    main()
