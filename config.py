# Change these settings to customize the ASCII portrait.

INPUT_FILENAME = "portrait.webp"

# Larger width generally preserves more detail but creates a larger text file.
ASCII_WIDTH = 180

# Dark characters are used for darker pixels; spaces represent transparency.
ASCII_CHARACTERS = "@%#*+=-:. "

# Pixels with alpha below this value are treated as background.
ALPHA_THRESHOLD = 100

# Character cells are taller than they are wide in most terminal fonts.
# This correction helps keep faces and bodies from looking stretched.
CHARACTER_ASPECT_CORRECTION = 0.50
