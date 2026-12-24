# Two-Person ASCII Portrait

This Python project removes the background from a photo, then converts the
remaining visible people into ASCII characters. It is designed to keep both
people together in the same composition.

## Project structure

```text
ascii_portrait_project/
├── input/
│   └── portrait.webp
├── output/
├── src/
│   ├── __init__.py
│   ├── background.py
│   ├── converter.py
│   └── exporter.py
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer is recommended.
- Internet access may be needed the first time `rembg` downloads its model.

## Setup in VS Code

Open this project folder in VS Code, then run these commands in the terminal:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate
```

Install packages:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## Output files

The `output` folder will contain:

- `people_no_background.png` — background-removed image.
- `ascii_portrait.txt` — plain text ASCII portrait.
- `ascii_portrait.png` — image preview of the ASCII text.

## Change the detail level

Open `main.py` and change `width=180`:

- 100: smaller output
- 150: medium detail
- 180: high detail
- 220: larger output

For best proportions, view the TXT file in a monospaced font such as Consolas.

## Important note

ASCII art is a character-based approximation of the original photo, not a
pixel-perfect reproduction. Background-removal models can sometimes remove
fine hair edges or parts of clothing. Inspect `people_no_background.png`
and adjust the background-removal result if needed.
