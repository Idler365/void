"""
Transition effects and utility functions for smooth chapter changes.
These create professional-looking transitions between sections.
"""
from manim import *
from .colors import *


def create_chapter_title(chapter_number, chapter_name, subtitle=""):
    """
    Creates a standardized chapter title card.

    Args:
        chapter_number: The chapter number (e.g., 1, 2, 3)
        chapter_name: The name of the chapter
        subtitle: Optional subtitle for additional context

    Returns:
        VGroup containing the chapter title elements
    """
    # Chapter number (large)
    chapter_num = Text(
        f"Chapter {chapter_number}",
        font_size=48,
        color=PRIMARY_COLOR,
        weight=BOLD
    )

    # Chapter name (main title)
    title = Text(
        chapter_name,
        font_size=60,
        color=TEXT_COLOR,
        weight=BOLD
    )

    # Optional subtitle
    if subtitle:
        sub = Text(
            subtitle,
            font_size=36,
            color=SECONDARY_COLOR,
            slant=ITALIC
        )
        group = VGroup(chapter_num, title, sub).arrange(DOWN, buff=0.5)
    else:
        group = VGroup(chapter_num, title).arrange(DOWN, buff=0.5)

    # Add decorative underline
    underline = Line(
        LEFT * 3, RIGHT * 3,
        color=ACCENT_COLOR,
        stroke_width=4
    ).next_to(group, DOWN, buff=0.3)

    return VGroup(group, underline)


def create_section_header(section_name):
    """
    Creates a section header for subsections within chapters.

    Args:
        section_name: Name of the section

    Returns:
        VGroup containing the section header
    """
    text = Text(section_name, font_size=44, color=ACCENT_COLOR, weight=BOLD)
    underline = Line(
        text.get_left(), text.get_right(),
        color=ACCENT_COLOR,
        stroke_width=3
    ).next_to(text, DOWN, buff=0.1)

    return VGroup(text, underline)


def create_summary_box(title, points):
    """
    Creates a summary box with key points.

    Args:
        title: Title of the summary (e.g., "Chapter Summary")
        points: List of strings, each being a key point

    Returns:
        VGroup containing the summary box
    """
    # Title
    summary_title = Text(title, font_size=48, color=PRIMARY_COLOR, weight=BOLD)

    # Create bullet points
    bullet_points = VGroup()
    for i, point in enumerate(points):
        bullet = Text("•", font_size=36, color=ACCENT_COLOR)
        text = Text(point, font_size=32, color=TEXT_COLOR)
        line = VGroup(bullet, text).arrange(RIGHT, buff=0.3)
        bullet_points.add(line)

    bullet_points.arrange(DOWN, aligned_edge=LEFT, buff=0.4)

    # Combine title and points
    content = VGroup(summary_title, bullet_points).arrange(DOWN, buff=0.7)

    # Create background box
    box = SurroundingRectangle(
        content,
        color=PRIMARY_COLOR,
        buff=0.5,
        corner_radius=0.2,
        stroke_width=3
    )
    box.set_fill(HIGHLIGHT_BG, opacity=0.3)

    return VGroup(box, content)


def fade_transition(scene, wait_time=0.5):
    """
    Simple fade to black transition.

    Args:
        scene: The Manim scene object
        wait_time: Time to wait in black
    """
    black_screen = Rectangle(
        width=config.frame_width,
        height=config.frame_height,
        fill_color=BLACK,
        fill_opacity=1,
        stroke_width=0
    )
    scene.play(FadeIn(black_screen))
    scene.wait(wait_time)
    scene.play(FadeOut(black_screen))


def wipe_transition(scene, direction=RIGHT):
    """
    Wipe transition effect.

    Args:
        scene: The Manim scene object
        direction: Direction of the wipe (RIGHT, LEFT, UP, DOWN)
    """
    wipe_rect = Rectangle(
        width=config.frame_width,
        height=config.frame_height,
        fill_color=BLACK,
        fill_opacity=1,
        stroke_width=0
    )

    if direction in [RIGHT, LEFT]:
        wipe_rect.stretch_to_fit_width(0)
        scene.play(
            wipe_rect.animate.stretch_to_fit_width(config.frame_width),
            run_time=1
        )
    else:
        wipe_rect.stretch_to_fit_height(0)
        scene.play(
            wipe_rect.animate.stretch_to_fit_height(config.frame_height),
            run_time=1
        )

    scene.wait(0.3)
