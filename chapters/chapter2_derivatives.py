"""
Chapter 2: Differential Calculus of Single-Variable Functions

This chapter covers derivatives:
- What is a derivative?
- Geometric interpretation (slope of tangent line)
- Derivative rules and formulas
- Applications of derivatives
"""
from manim import *
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.colors import *
from utils.transitions import *


class Chapter2Derivatives(Scene):
    def construct(self):
        """Main construction method for Chapter 2."""
        # Chapter title
        self.show_chapter_title()
        self.wait(1)

        # Section 1: What is a derivative?
        self.intro_to_derivatives()

        # Section 2: Geometric interpretation
        self.geometric_interpretation()

        # Section 3: Derivative rules
        self.derivative_rules()

        # Section 4: Example calculation
        self.derivative_example()

        # Chapter summary
        self.show_chapter_summary()

    def show_chapter_title(self):
        """Display the chapter title card."""
        title_card = create_chapter_title(
            2,
            "Differential Calculus",
            "Understanding Rates of Change"
        )

        self.play(FadeIn(title_card, shift=DOWN), run_time=2)
        self.wait(2)
        self.play(FadeOut(title_card), run_time=1)

    def intro_to_derivatives(self):
        """Introduce the concept of derivatives."""
        # Section header
        header = create_section_header("What is a Derivative?")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Definition
        definition = Text(
            "The derivative measures the rate of change",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(definition), run_time=2)
        self.wait(1)

        # Derivative notation
        notations = VGroup(
            MathTex(r"f'(x)", font_size=42, color=DERIVATIVE_COLOR),
            MathTex(r"\frac{df}{dx}", font_size=42, color=DERIVATIVE_COLOR),
            MathTex(r"\frac{d}{dx}f(x)", font_size=42, color=DERIVATIVE_COLOR)
        ).arrange(RIGHT, buff=1).next_to(definition, DOWN, buff=1)

        notation_label = Text(
            "All mean the same thing!",
            font_size=28,
            color=ACCENT_COLOR,
            slant=ITALIC
        ).next_to(notations, DOWN, buff=0.5)

        self.play(Write(notations), run_time=2)
        self.wait(1)
        self.play(Write(notation_label), run_time=1)
        self.wait(2)

        # Formal definition
        formal_def = MathTex(
            r"f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}",
            font_size=44,
            color=PRIMARY_COLOR
        ).next_to(notation_label, DOWN, buff=1)

        self.play(Write(formal_def), run_time=2)
        self.wait(3)

        # Clear for next section
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def geometric_interpretation(self):
        """Show the geometric meaning of derivatives."""
        # Section header
        header = create_section_header("Geometric Interpretation")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Explanation
        explanation = Text(
            "The derivative is the slope of the tangent line",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(explanation), run_time=2)
        self.wait(1)

        # Create axes and graph
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 10, 2],
            x_length=7,
            y_length=5,
            axis_config={"color": AXIS_COLOR, "include_tip": True},
        ).to_edge(DOWN, buff=0.5)

        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")

        # Graph of x²
        graph = axes.plot(
            lambda x: 0.5 * x**2 + 1,
            color=FUNCTION_COLOR,
            stroke_width=4
        )

        graph_label = MathTex(
            r"f(x) = \frac{1}{2}x^2 + 1",
            color=FUNCTION_COLOR,
            font_size=36
        ).next_to(axes, UP, buff=0.3).to_edge(LEFT, buff=0.5)

        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
            Create(graph),
            Write(graph_label),
            run_time=2
        )
        self.wait(1)

        # Show secant line becoming tangent line
        x_val = 2
        point = Dot(axes.c2p(x_val, 0.5 * x_val**2 + 1), color=PRIMARY_COLOR, radius=0.08)

        self.play(FadeIn(point), run_time=0.5)
        self.wait(0.5)

        # Create secant line with another point
        h_values = [2, 1, 0.5, 0.2, 0.1]
        for i, h in enumerate(h_values):
            x2 = x_val + h
            y2 = 0.5 * x2**2 + 1

            second_point = Dot(axes.c2p(x2, y2), color=SECONDARY_COLOR, radius=0.08)

            # Calculate slope
            slope = (y2 - (0.5 * x_val**2 + 1)) / h

            # Create secant/tangent line
            line_left = axes.c2p(x_val - 1, (0.5 * x_val**2 + 1) + slope * (-1))
            line_right = axes.c2p(x_val + 2, (0.5 * x_val**2 + 1) + slope * 2)
            line = Line(line_left, line_right, color=ACCENT_COLOR, stroke_width=3)

            # Label
            if i == 0:
                label = Text("Secant line", font_size=24, color=ACCENT_COLOR)
            elif i == len(h_values) - 1:
                label = Text("Tangent line!", font_size=24, color=ACCENT_COLOR)
            else:
                label = Text(f"h = {h}", font_size=24, color=ACCENT_COLOR)

            label.next_to(line, UP, buff=0.2).shift(RIGHT * 1)

            if i == 0:
                self.play(
                    FadeIn(second_point),
                    Create(line),
                    Write(label),
                    run_time=1
                )
            else:
                self.play(
                    second_point.animate.move_to(axes.c2p(x2, y2)),
                    Transform(line, Line(line_left, line_right, color=ACCENT_COLOR, stroke_width=3)),
                    Transform(label, label),
                    run_time=1.5
                )

            self.wait(0.5)

        # Show derivative value
        derivative_value = MathTex(
            r"f'(2) = 2",
            font_size=40,
            color=DERIVATIVE_COLOR
        ).to_edge(RIGHT, buff=0.5).shift(UP * 2)

        self.play(Write(derivative_value), run_time=1)
        self.wait(3)

        # Clear for next section
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def derivative_rules(self):
        """Show common derivative rules."""
        # Section header
        header = create_section_header("Common Derivative Rules")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Create a table of rules
        rules = VGroup(
            VGroup(
                Text("Power Rule:", font_size=32, color=ACCENT_COLOR),
                MathTex(r"\frac{d}{dx}(x^n) = nx^{n-1}", font_size=36, color=TEXT_COLOR)
            ).arrange(RIGHT, buff=0.5),

            VGroup(
                Text("Constant Multiple:", font_size=32, color=ACCENT_COLOR),
                MathTex(r"\frac{d}{dx}(cf) = c\frac{df}{dx}", font_size=36, color=TEXT_COLOR)
            ).arrange(RIGHT, buff=0.5),

            VGroup(
                Text("Sum Rule:", font_size=32, color=ACCENT_COLOR),
                MathTex(r"\frac{d}{dx}(f+g) = \frac{df}{dx} + \frac{dg}{dx}", font_size=36, color=TEXT_COLOR)
            ).arrange(RIGHT, buff=0.5),

            VGroup(
                Text("Product Rule:", font_size=32, color=ACCENT_COLOR),
                MathTex(r"\frac{d}{dx}(fg) = f\frac{dg}{dx} + g\frac{df}{dx}", font_size=36, color=TEXT_COLOR)
            ).arrange(RIGHT, buff=0.5),

            VGroup(
                Text("Chain Rule:", font_size=32, color=ACCENT_COLOR),
                MathTex(r"\frac{d}{dx}f(g(x)) = f'(g(x)) \cdot g'(x)", font_size=36, color=TEXT_COLOR)
            ).arrange(RIGHT, buff=0.5)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6).next_to(header, DOWN, buff=1)

        # Animate each rule appearing
        for rule in rules:
            self.play(Write(rule), run_time=1.5)
            self.wait(1)

        self.wait(3)

        # Clear for next section
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def derivative_example(self):
        """Work through a concrete derivative example."""
        # Section header
        header = create_section_header("Example: Finding a Derivative")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Problem
        problem = MathTex(
            r"\text{Find } \frac{d}{dx}(3x^4 - 2x^2 + 5)",
            font_size=44,
            color=EXAMPLE_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(problem), run_time=2)
        self.wait(1)

        # Solution steps
        steps = VGroup(
            MathTex(r"\text{Step 1: Apply sum rule}", font_size=32, color=ACCENT_COLOR),
            MathTex(
                r"= \frac{d}{dx}(3x^4) - \frac{d}{dx}(2x^2) + \frac{d}{dx}(5)",
                font_size=38,
                color=TEXT_COLOR
            ),

            MathTex(r"\text{Step 2: Apply power rule}", font_size=32, color=ACCENT_COLOR),
            MathTex(
                r"= 3 \cdot 4x^3 - 2 \cdot 2x + 0",
                font_size=38,
                color=TEXT_COLOR
            ),

            MathTex(r"\text{Step 3: Simplify}", font_size=32, color=ACCENT_COLOR),
            MathTex(
                r"= 12x^3 - 4x",
                font_size=44,
                color=DERIVATIVE_COLOR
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
            color=DERIVATIVE_COLOR,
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
            "Chapter 2 Summary",
            [
                "Derivatives measure rates of change",
                "Geometrically: slope of the tangent line",
                "Power rule: d/dx(x^n) = nx^(n-1)",
                "Use derivative rules to solve problems efficiently"
            ]
        )

        self.play(FadeIn(summary, shift=UP), run_time=2)
        self.wait(4)
        self.play(FadeOut(summary), run_time=1)
