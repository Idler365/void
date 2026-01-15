"""
Calculus Video Series - Main File
==================================

This is the main file that combines all chapters into a complete video.

To render the full video:
    manim -pqh calculus_video.py CalculusVideoSeries

To render individual chapters:
    manim -pqh calculus_video.py OpeningScene
    manim -pqh calculus_video.py TransitionToChapter1
    manim -pqh calculus_video.py Chapter1Scene
    ... etc

Quality settings:
    -ql: Low quality (480p15) - for quick previews
    -qm: Medium quality (720p30) - for testing
    -qh: High quality (1080p60) - for final video
    -qk: 4K quality (2160p60) - for professional output
"""

from manim import *
from utils.colors import *
from utils.transitions import *
from chapters.chapter1_limits import Chapter1Limits
from chapters.chapter2_derivatives import Chapter2Derivatives
from chapters.chapter3_integrals import Chapter3Integrals


class OpeningScene(Scene):
    """
    Opening animation for the video series.

    CUSTOMIZATION TIP:
    - Change the title text to customize your branding
    - Modify colors in utils/colors.py
    - Adjust animation timing by changing run_time parameters
    - Add your logo by using ImageMobject
    """
    def construct(self):
        # Main title
        title = Text(
            "Calculus Explained",
            font_size=72,
            color=PRIMARY_COLOR,
            weight=BOLD
        )

        subtitle = Text(
            "A Visual Journey Through Mathematics",
            font_size=36,
            color=TEXT_COLOR,
            slant=ITALIC
        ).next_to(title, DOWN, buff=0.5)

        # Animate title entrance
        self.play(
            Write(title, run_time=2),
            FadeIn(subtitle, shift=UP),
            run_time=2
        )
        self.wait(1)

        # Add decorative mathematical symbols floating around
        symbols = VGroup(
            MathTex(r"\int", font_size=60, color=INTEGRAL_COLOR),
            MathTex(r"\frac{dy}{dx}", font_size=50, color=DERIVATIVE_COLOR),
            MathTex(r"\lim", font_size=55, color=LIMIT_COLOR),
            MathTex(r"\sum", font_size=60, color=ACCENT_COLOR),
            MathTex(r"f(x)", font_size=50, color=FUNCTION_COLOR),
        )

        # Position symbols around the screen
        positions = [
            UP * 2 + LEFT * 5,
            UP * 2 + RIGHT * 5,
            DOWN * 2 + LEFT * 5,
            DOWN * 2 + RIGHT * 5,
            UP * 3
        ]

        for symbol, pos in zip(symbols, positions):
            symbol.move_to(pos)

        # Animate symbols appearing
        self.play(
            *[FadeIn(symbol, scale=0.5) for symbol in symbols],
            run_time=2
        )

        # Make symbols orbit slightly
        self.play(
            *[Rotate(symbol, angle=PI/6, about_point=ORIGIN) for symbol in symbols],
            run_time=2
        )
        self.wait(1)

        # Show what we'll cover
        topics_title = Text(
            "What You'll Learn:",
            font_size=40,
            color=ACCENT_COLOR,
            weight=BOLD
        ).to_edge(UP, buff=1)

        topics = VGroup(
            Text("• Limits and Continuity", font_size=32, color=TEXT_COLOR),
            Text("• Derivatives and Rates of Change", font_size=32, color=TEXT_COLOR),
            Text("• Integrals and Area", font_size=32, color=TEXT_COLOR)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)

        # Fade out title and symbols, show topics
        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            FadeOut(symbols),
            run_time=1
        )

        self.play(
            Write(topics_title),
            run_time=1
        )
        self.wait(0.5)

        for topic in topics:
            self.play(FadeIn(topic, shift=RIGHT), run_time=0.8)
            self.wait(0.3)

        self.wait(2)

        # Fade out
        self.play(
            FadeOut(topics_title),
            FadeOut(topics),
            run_time=1
        )
        self.wait(0.5)


class TransitionToChapter1(Scene):
    """Transition scene to Chapter 1."""
    def construct(self):
        fade_transition(self, wait_time=0.3)


class Chapter1Scene(Chapter1Limits):
    """Chapter 1: Limits, Functions, and Continuity"""
    pass


class TransitionToChapter2(Scene):
    """Transition scene to Chapter 2."""
    def construct(self):
        # Create a visual transition
        transition_text = Text(
            "Chapter 1 Complete!",
            font_size=48,
            color=PRIMARY_COLOR
        )
        next_text = Text(
            "Next: Derivatives",
            font_size=40,
            color=SECONDARY_COLOR
        ).next_to(transition_text, DOWN, buff=0.5)

        self.play(FadeIn(transition_text, scale=0.8), run_time=1)
        self.wait(0.5)
        self.play(Write(next_text), run_time=1)
        self.wait(1)
        self.play(FadeOut(transition_text), FadeOut(next_text), run_time=1)
        self.wait(0.3)


class Chapter2Scene(Chapter2Derivatives):
    """Chapter 2: Differential Calculus"""
    pass


class TransitionToChapter3(Scene):
    """Transition scene to Chapter 3."""
    def construct(self):
        transition_text = Text(
            "Chapter 2 Complete!",
            font_size=48,
            color=PRIMARY_COLOR
        )
        next_text = Text(
            "Next: Integrals",
            font_size=40,
            color=SECONDARY_COLOR
        ).next_to(transition_text, DOWN, buff=0.5)

        self.play(FadeIn(transition_text, scale=0.8), run_time=1)
        self.wait(0.5)
        self.play(Write(next_text), run_time=1)
        self.wait(1)
        self.play(FadeOut(transition_text), FadeOut(next_text), run_time=1)
        self.wait(0.3)


class Chapter3Scene(Chapter3Integrals):
    """Chapter 3: Integral Calculus"""
    pass


class ClosingScene(Scene):
    """
    Closing scene for the video series.

    CUSTOMIZATION TIP:
    - Add your social media handles
    - Include a call-to-action
    - Add your channel logo
    """
    def construct(self):
        # Thank you message
        thank_you = Text(
            "Thank You for Watching!",
            font_size=60,
            color=PRIMARY_COLOR,
            weight=BOLD
        )

        self.play(Write(thank_you, run_time=2))
        self.wait(1)

        # Summary
        summary_title = Text(
            "You've learned:",
            font_size=36,
            color=ACCENT_COLOR
        ).next_to(thank_you, DOWN, buff=1)

        summary_points = VGroup(
            Text("✓ Limits and Continuity", font_size=32, color=FUNCTION_COLOR),
            Text("✓ Derivatives and Rates of Change", font_size=32, color=DERIVATIVE_COLOR),
            Text("✓ Integrals and Area Under Curves", font_size=32, color=INTEGRAL_COLOR)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(summary_title, DOWN, buff=0.5)

        self.play(
            FadeOut(thank_you, shift=UP),
            run_time=1
        )
        self.play(Write(summary_title), run_time=1)
        self.wait(0.5)

        for point in summary_points:
            self.play(FadeIn(point, shift=RIGHT), run_time=0.7)
            self.wait(0.3)

        self.wait(2)

        # Call to action
        cta = Text(
            "Keep Learning & Practicing!",
            font_size=44,
            color=SECONDARY_COLOR,
            slant=ITALIC
        ).to_edge(DOWN, buff=1.5)

        self.play(Write(cta, run_time=2))
        self.wait(3)

        # Fade out everything
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=2)
        self.wait(0.5)


class CalculusVideoSeries(Scene):
    """
    Complete video series - renders all scenes in sequence.

    This is the master scene that combines everything.
    Render this for the full video!

    Command: manim -pqh calculus_video.py CalculusVideoSeries
    """
    def construct(self):
        # Opening
        opening = OpeningScene()
        opening.construct()

        # Chapter 1
        TransitionToChapter1().construct()
        Chapter1Scene().construct()

        # Chapter 2
        TransitionToChapter2().construct()
        Chapter2Scene().construct()

        # Chapter 3
        TransitionToChapter3().construct()
        Chapter3Scene().construct()

        # Closing
        ClosingScene().construct()


# Convenience: Render individual sections
class PreviewOpening(OpeningScene):
    """Quick preview of just the opening. Command: manim -pql calculus_video.py PreviewOpening"""
    pass


class PreviewChapter1(Chapter1Limits):
    """Quick preview of Chapter 1. Command: manim -pql calculus_video.py PreviewChapter1"""
    pass


class PreviewChapter2(Chapter2Derivatives):
    """Quick preview of Chapter 2. Command: manim -pql calculus_video.py PreviewChapter2"""
    pass


class PreviewChapter3(Chapter3Integrals):
    """Quick preview of Chapter 3. Command: manim -pql calculus_video.py PreviewChapter3"""
    pass
