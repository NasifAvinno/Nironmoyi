
import pygame
import sys


def show_ascii_animation(
    ascii_art: str,
    screen_width: int = 1200,
    screen_height: int = 800,
    font_size: int = 8,
    speed: float = 3.0,
):
    """
    Display the ASCII portrait as a moving animation.
    The portrait moves horizontally and bounces at screen edges.
    """

    pygame.init()

    screen = pygame.display.set_mode(
        (screen_width, screen_height)
    )

    pygame.display.set_caption("Moving ASCII Portrait")

    clock = pygame.time.Clock()

    # Black background and white ASCII characters.
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)

    # Use a monospaced font to preserve ASCII alignment.
    font = pygame.font.SysFont("consolas", font_size)

    lines = ascii_art.splitlines()

    if not lines:
        print("ASCII portrait is empty.")
        pygame.quit()
        return

    # Calculate portrait dimensions.
    char_width = font.size("M")[0]
    line_height = font.get_linesize()

    portrait_width = max(len(line) for line in lines) * char_width
    portrait_height = len(lines) * line_height

    # Create a transparent surface for the portrait.
    portrait = pygame.Surface(
        (max(1, portrait_width), max(1, portrait_height)),
        pygame.SRCALPHA
    )

    # Draw every ASCII line.
    for row, line in enumerate(lines):

        text_surface = font.render(
            line,
            True,
            WHITE
        )

        portrait.blit(
            text_surface,
            (0, row * line_height)
        )

    # Resize portrait if it is larger than the screen.
    scale = min(
        1.0,
        (screen_width - 40) / portrait.get_width(),
        (screen_height - 40) / portrait.get_height()
    )

    if scale < 1.0:

        new_width = max(1, int(portrait.get_width() * scale))
        new_height = max(1, int(portrait.get_height() * scale))

        portrait = pygame.transform.smoothscale(
            portrait,
            (new_width, new_height)
        )

    portrait_width = portrait.get_width()
    portrait_height = portrait.get_height()

    # Starting position.
    x = 0
    y = (screen_height - portrait_height) // 2

    # Movement direction.
    direction = 1

    running = True

    while running:

        # Handle window events.
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

        # Move portrait horizontally.
        x += speed * direction

        # Bounce from the right edge.
        if x + portrait_width >= screen_width:

            x = screen_width - portrait_width
            direction = -1

        # Bounce from the left edge.
        if x <= 0:

            x = 0
            direction = 1

        # Clear screen.
        screen.fill(BLACK)

        # Draw moving portrait.
        screen.blit(
            portrait,
            (int(x), int(y))
        )

        # Update display.
        pygame.display.flip()

        clock.tick(60)

    pygame.quit()
    sys.exit()
