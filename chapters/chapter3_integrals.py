"""
Chapter 3: Integral Calculus of Single-Variable Functions

This chapter covers integrals:
- What is an integral?
- Geometric interpretation (area under curve)
- Fundamental Theorem of Calculus
- Integration techniques
"""
from manim import *
import sys
import os
import numpy as np

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.colors import *
from utils.transitions import *


class Chapter3Integrals(Scene):
    def construct(self):
        """Main construction method for Chapter 3."""
        # Chapter title
        self.show_chapter_title()
        self.wait(1)

        # Section 1: What is an integral?
        self.intro_to_integrals()

        # Section 2: Geometric interpretation
        self.geometric_interpretation()

        # Section 3: Fundamental Theorem of Calculus
        self.fundamental_theorem()

        # Section 4: Integration example
        self.integration_example()

        # Chapter summary
        self.show_chapter_summary()

    def show_chapter_title(self):
        """Display the chapter title card."""
        title_card = create_chapter_title(
            3,
            "Integral Calculus",
            "Accumulation and Area"
        )

        self.play(FadeIn(title_card, shift=DOWN), run_time=2)
        self.wait(2)
        self.play(FadeOut(title_card), run_time=1)

    def intro_to_integrals(self):
        """Introduce the concept of integrals."""
        # Section header
        header = create_section_header("What is an Integral?")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Definition
        definition = Text(
            "The integral measures accumulation and area",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(definition), run_time=2)
        self.wait(1)

        # Integral notation
        notations = VGroup(
            MathTex(r"\int f(x) \, dx", font_size=48, color=INTEGRAL_COLOR),
            Text("Indefinite integral", font_size=28, color=ACCENT_COLOR)
        ).arrange(DOWN, buff=0.3)

        notations2 = VGroup(
            MathTex(r"\int_a^b f(x) \, dx", font_size=48, color=INTEGRAL_COLOR),
            Text("Definite integral", font_size=28, color=ACCENT_COLOR)
        ).arrange(DOWN, buff=0.3)

        both_notations = VGroup(notations, notations2).arrange(RIGHT, buff=2).next_to(
            definition, DOWN, buff=1
        )

        self.play(Write(both_notations), run_time=3)
        self.wait(2)

        # Key insight
        insight = Text(
            "Integration is the inverse of differentiation!",
            font_size=32,
            color=PRIMARY_COLOR,
            slant=ITALIC
        ).next_to(both_notations, DOWN, buff=1)

        self.play(Write(insight), run_time=2)
        self.wait(3)

        # Clear for next section
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def geometric_interpretation(self):
        """Show the geometric meaning of integrals."""
        # Section header
        header = create_section_header("Geometric Interpretation")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Explanation
        explanation = Text(
            "The definite integral is the area under the curve",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(explanation), run_time=2)
        self.wait(1)

        # Create axes and graph
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 5, 1],
            x_length=7,
            y_length=4.5,
            axis_config={"color": AXIS_COLOR, "include_tip": True},
        ).to_edge(DOWN, buff=0.5)

        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")

        # Graph of a simple function
        graph = axes.plot(
            lambda x: 0.3 * x**2 + 1,
            color=FUNCTION_COLOR,
            stroke_width=4
        )

        graph_label = MathTex(
            r"f(x) = 0.3x^2 + 1",
            color=FUNCTION_COLOR,
            font_size=36
        ).next_to(axes, UP, buff=0.2).to_edge(LEFT, buff=0.5)

        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
            Create(graph),
            Write(graph_label),
            run_time=2
        )
        self.wait(1)

        # Show Riemann sum approximation
        a, b = 1, 3
        n_rectangles = [4, 8, 16]

        # Mark the bounds
        left_line = DashedLine(
            axes.c2p(a, 0),
            axes.c2p(a, 0.3 * a**2 + 1),
            color=PRIMARY_COLOR,
            stroke_width=2
        )
        right_line = DashedLine(
            axes.c2p(b, 0),
            axes.c2p(b, 0.3 * b**2 + 1),
            color=PRIMARY_COLOR,
            stroke_width=2
        )

        bounds_label = MathTex(
            r"\int_1^3 f(x) \, dx",
            font_size=40,
            color=INTEGRAL_COLOR
        ).to_edge(RIGHT, buff=0.5).shift(UP * 2)

        self.play(
            Create(left_line),
            Create(right_line),
            Write(bounds_label),
            run_time=2
        )
        self.wait(1)

        # Animate Riemann sum with increasing rectangles
        for i, n in enumerate(n_rectangles):
            rectangles = VGroup()
            dx = (b - a) / n

            for j in range(n):
                x = a + j * dx
                height = 0.3 * x**2 + 1

                rect = Rectangle(
                    width=axes.get_x_unit_size() * dx,
                    height=axes.get_y_unit_size() * height,
                    fill_color=INTEGRAL_COLOR,
                    fill_opacity=0.5,
                    stroke_color=INTEGRAL_COLOR,
                    stroke_width=1
                ).move_to(axes.c2p(x + dx/2, height/2), aligned_edge=DOWN)

                rectangles.add(rect)

            rect_label = Text(
                f"{n} rectangles",
                font_size=28,
                color=ACCENT_COLOR
            ).to_edge(RIGHT, buff=0.5).shift(DOWN * 1)

            if i == 0:
                self.play(
                    Create(rectangles),
                    Write(rect_label),
                    run_time=2
                )
            else:
                old_label = rect_label
                self.play(
                    Transform(rectangles, rectangles),
                    Transform(rect_label, rect_label),
                    run_time=2
                )

            self.wait(1)

        # Show final area
        area = axes.get_area(
            graph,
            x_range=[a, b],
            color=INTEGRAL_COLOR,
            opacity=0.7
        )

        final_text = Text(
            "As n → ∞, we get the exact area",
            font_size=28,
            color=PRIMARY_COLOR
        ).to_edge(RIGHT, buff=0.5).shift(DOWN * 2)

        self.play(
            FadeOut(rectangles),
            FadeIn(area),
            Transform(rect_label, final_text),
            run_time=2
        )
        self.wait(3)

        # Clear for next section
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def fundamental_theorem(self):
        """Explain the Fundamental Theorem of Calculus."""
        # Section header
        header = create_section_header("Fundamental Theorem of Calculus")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # The theorem connects derivatives and integrals
        explanation = Text(
            "This theorem connects differentiation and integration",
            font_size=32,
            color=TEXT_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(explanation), run_time=2)
        self.wait(1)

        # Part 1
        part1_title = Text("Part 1:", font_size=36, color=ACCENT_COLOR, weight=BOLD)
        part1_eq = MathTex(
            r"\frac{d}{dx} \int_a^x f(t) \, dt = f(x)",
            font_size=44,
            color=PRIMARY_COLOR
        )
        part1 = VGroup(part1_title, part1_eq).arrange(DOWN, buff=0.4).next_to(
            explanation, DOWN, buff=1
        )

        self.play(Write(part1), run_time=2)
        self.wait(2)

        # Part 2
        part2_title = Text("Part 2:", font_size=36, color=ACCENT_COLOR, weight=BOLD)
        part2_eq = MathTex(
            r"\int_a^b f(x) \, dx = F(b) - F(a)",
            font_size=44,
            color=SECONDARY_COLOR
        )
        part2_note = Text(
            "where F'(x) = f(x)",
            font_size=28,
            color=TEXT_COLOR,
            slant=ITALIC
        )
        part2 = VGroup(part2_title, part2_eq, part2_note).arrange(DOWN, buff=0.3).next_to(
            part1, DOWN, buff=1
        )

        self.play(Write(part2), run_time=2)
        self.wait(3)

        # Highlight the key insight
        key_insight = Text(
            "To integrate, find the antiderivative!",
            font_size=36,
            color=INTEGRAL_COLOR,
            weight=BOLD
        ).to_edge(DOWN, buff=1)

        self.play(Write(key_insight), run_time=2)
        self.wait(3)

        # Clear for next section
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def integration_example(self):
        """Work through a concrete integration example."""
        # Section header
        header = create_section_header("Example: Computing an Integral")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Problem
        problem = MathTex(
            r"\int_0^2 (3x^2 + 2x) \, dx",
            font_size=48,
            color=EXAMPLE_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(problem), run_time=2)
        self.wait(1)

        # Solution steps
        steps = VGroup(
            MathTex(r"\text{Step 1: Find the antiderivative}", font_size=32, color=ACCENT_COLOR),
            MathTex(
                r"F(x) = x^3 + x^2 + C",
                font_size=40,
                color=TEXT_COLOR
            ),

            MathTex(r"\text{Step 2: Apply the limits}", font_size=32, color=ACCENT_COLOR),
            MathTex(
                r"= F(2) - F(0)",
                font_size=40,
                color=TEXT_COLOR
            ),

            MathTex(r"\text{Step 3: Evaluate}", font_size=32, color=ACCENT_COLOR),
            MathTex(
                r"= (2^3 + 2^2) - (0^3 + 0^2)",
                font_size=40,
                color=TEXT_COLOR
            ),

            MathTex(r"\text{Step 4: Simplify}", font_size=32, color=ACCENT_COLOR),
            MathTex(
                r"= 12",
                font_size=48,
                color=INTEGRAL_COLOR
            )
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).next_to(problem, DOWN, buff=1)

        # Animate steps
        for i in range(0, len(steps), 2):
            self.play(Write(steps[i]), run_time=1)
            self.wait(0.5)
            self.play(Write(steps[i+1]), run_time=1.5)
            self.wait(1.5)

        # Box the final answer
        answer_box = SurroundingRectangle(
            steps[-1],
            color=INTEGRAL_COLOR,
            buff=0.2,
            corner_radius=0.1
        )
        self.play(Create(answer_box), run_time=1)
        self.wait(3)

        # Clear for summary
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def show_chapter_summary(self):
        """Display chapter summary."""
        summary = create_summary_box(
            "Chapter 3 Summary",
            [
                "Integrals measure accumulation and area",
                "Geometrically: area under the curve",
                "Fundamental Theorem links derivatives and integrals",
                "To integrate: find antiderivative and apply limits"
            ]
        )

        self.play(FadeIn(summary, shift=UP), run_time=2)
        self.wait(4)
        self.play(FadeOut(summary), run_time=1)
