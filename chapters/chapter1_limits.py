"""
Chapter 1: Limits, Functions, and Continuity

This chapter introduces the fundamental concepts of calculus:
- What are functions?
- Understanding limits
- Continuity and discontinuity
"""
from manim import *
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.colors import *
from utils.transitions import *


class Chapter1Limits(Scene):
    def construct(self):
        """Main construction method for Chapter 1."""
        # Chapter title
        self.show_chapter_title()
        self.wait(1)

        # Section 1: Functions
        self.intro_to_functions()

        # Section 2: Limits
        self.intro_to_limits()

        # Section 3: Limit example
        self.limit_example()

        # Section 4: Continuity
        self.intro_to_continuity()

        # Chapter summary
        self.show_chapter_summary()

    def show_chapter_title(self):
        """Display the chapter title card."""
        title_card = create_chapter_title(
            1,
            "Limits, Functions, and Continuity",
            "The Foundation of Calculus"
        )

        self.play(FadeIn(title_card, shift=DOWN), run_time=2)
        self.wait(2)
        self.play(FadeOut(title_card), run_time=1)

    def intro_to_functions(self):
        """Introduce the concept of functions."""
        # Section header
        header = create_section_header("What is a Function?")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Definition
        definition = Text(
            "A function maps each input to exactly one output",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(definition), run_time=2)
        self.wait(1)

        # Example: f(x) = x²
        function_text = MathTex(
            r"f(x) = x^2",
            font_size=48,
            color=FUNCTION_COLOR
        ).next_to(definition, DOWN, buff=0.8)

        self.play(Write(function_text), run_time=1)
        self.wait(1)

        # Create axes and graph
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[0, 9, 1],
            x_length=6,
            y_length=4,
            axis_config={"color": AXIS_COLOR, "include_tip": True},
        ).scale(0.7).to_edge(DOWN, buff=0.5)

        # Labels
        x_label = axes.get_x_axis_label("x", edge=RIGHT, direction=RIGHT)
        y_label = axes.get_y_axis_label("y", edge=UP, direction=UP)

        # Graph of x²
        graph = axes.plot(lambda x: x**2, color=FUNCTION_COLOR, stroke_width=4)
        graph_label = axes.get_graph_label(
            graph,
            MathTex(r"y = x^2", color=FUNCTION_COLOR),
            x_val=2,
            direction=UP
        )

        # Animate graph creation
        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
            run_time=2
        )
        self.play(Create(graph), run_time=2)
        self.play(Write(graph_label), run_time=1)
        self.wait(2)

        # Show input-output example
        x_val = 2
        dot_x = Dot(axes.c2p(x_val, 0), color=PRIMARY_COLOR)
        dot_y = Dot(axes.c2p(x_val, x_val**2), color=SECONDARY_COLOR)

        input_label = MathTex(f"x = {x_val}", color=PRIMARY_COLOR).next_to(dot_x, DOWN)
        output_label = MathTex(f"f({x_val}) = {x_val**2}", color=SECONDARY_COLOR).next_to(dot_y, RIGHT)

        self.play(
            FadeIn(dot_x),
            Write(input_label),
            run_time=1
        )
        self.wait(0.5)

        # Draw vertical line to show mapping
        v_line = DashedLine(
            axes.c2p(x_val, 0),
            axes.c2p(x_val, x_val**2),
            color=ACCENT_COLOR,
            stroke_width=2
        )

        self.play(Create(v_line), run_time=1)
        self.play(
            FadeIn(dot_y),
            Write(output_label),
            run_time=1
        )
        self.wait(2)

        # Clear for next section
        self.play(
            *[FadeOut(mob) for mob in [
                header, definition, function_text, axes, x_label, y_label,
                graph, graph_label, dot_x, dot_y, input_label, output_label, v_line
            ]],
            run_time=1
        )

    def intro_to_limits(self):
        """Introduce the concept of limits."""
        # Section header
        header = create_section_header("Understanding Limits")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Explanation
        explanation = Text(
            "A limit describes where a function is heading",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(explanation), run_time=2)
        self.wait(1)

        # Limit notation
        limit_notation = MathTex(
            r"\lim_{x \to a} f(x) = L",
            font_size=52,
            color=LIMIT_COLOR
        ).next_to(explanation, DOWN, buff=0.8)

        self.play(Write(limit_notation), run_time=2)
        self.wait(1)

        # Explanation of parts
        explanation_parts = VGroup(
            Text("As x approaches a", font_size=28, color=PRIMARY_COLOR),
            Text("f(x) approaches L", font_size=28, color=SECONDARY_COLOR)
        ).arrange(DOWN, buff=0.3).next_to(limit_notation, DOWN, buff=0.8)

        self.play(Write(explanation_parts), run_time=2)
        self.wait(2)

        # Clear for next section
        self.play(
            *[FadeOut(mob) for mob in [
                header, explanation, limit_notation, explanation_parts
            ]],
            run_time=1
        )

    def limit_example(self):
        """Show a concrete limit example."""
        # Section header
        header = create_section_header("Example: Computing a Limit")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Problem
        problem = MathTex(
            r"\lim_{x \to 2} (3x + 1)",
            font_size=48,
            color=EXAMPLE_COLOR
        ).next_to(header, DOWN, buff=0.8)

        self.play(Write(problem), run_time=2)
        self.wait(1)

        # Create axes and graph
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 14, 2],
            x_length=6,
            y_length=4,
            axis_config={"color": AXIS_COLOR, "include_tip": True},
        ).scale(0.7).to_edge(DOWN, buff=0.5)

        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")

        # Graph of 3x + 1
        graph = axes.plot(
            lambda x: 3*x + 1,
            color=FUNCTION_COLOR,
            stroke_width=4,
            x_range=[0, 4]
        )

        graph_label = MathTex(
            r"f(x) = 3x + 1",
            color=FUNCTION_COLOR,
            font_size=36
        ).next_to(axes, RIGHT, buff=0.3)

        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
            Create(graph),
            Write(graph_label),
            run_time=2
        )
        self.wait(1)

        # Show approach from left and right
        target_x = 2
        target_y = 3 * target_x + 1

        # Point at x = 2
        target_dot = Dot(axes.c2p(target_x, target_y), color=SECONDARY_COLOR, radius=0.08)
        target_label = MathTex(
            r"(2, 7)",
            color=SECONDARY_COLOR,
            font_size=32
        ).next_to(target_dot, UP + RIGHT, buff=0.2)

        # Vertical line at x = 2
        v_line = DashedLine(
            axes.c2p(target_x, 0),
            axes.c2p(target_x, target_y),
            color=LIMIT_COLOR,
            stroke_width=2
        )

        self.play(
            Create(v_line),
            FadeIn(target_dot),
            Write(target_label),
            run_time=2
        )
        self.wait(1)

        # Show approaching from both sides with moving dots
        left_dot = Dot(axes.c2p(0.5, 3*0.5 + 1), color=PRIMARY_COLOR)
        right_dot = Dot(axes.c2p(3.5, 3*3.5 + 1), color=ACCENT_COLOR)

        self.play(FadeIn(left_dot), FadeIn(right_dot), run_time=0.5)

        # Animate dots moving toward x = 2
        self.play(
            left_dot.animate.move_to(axes.c2p(1.9, 3*1.9 + 1)),
            right_dot.animate.move_to(axes.c2p(2.1, 3*2.1 + 1)),
            run_time=2
        )
        self.wait(0.5)

        self.play(
            left_dot.animate.move_to(target_dot.get_center()),
            right_dot.animate.move_to(target_dot.get_center()),
            run_time=1.5
        )
        self.wait(1)

        # Solution
        solution = MathTex(
            r"\lim_{x \to 2} (3x + 1) = 3(2) + 1 = 7",
            font_size=42,
            color=EXAMPLE_COLOR
        ).to_edge(RIGHT, buff=0.5)

        self.play(Write(solution), run_time=2)
        self.wait(3)

        # Clear for next section
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=1
        )

    def intro_to_continuity(self):
        """Introduce continuity with examples."""
        # Section header
        header = create_section_header("Continuity")
        header.to_edge(UP)
        self.play(Write(header), run_time=1)
        self.wait(1)

        # Definition
        definition = VGroup(
            Text("A function is continuous at x = a if:", font_size=32, color=TEXT_COLOR),
            MathTex(r"1.\ f(a) \text{ exists}", font_size=28, color=ACCENT_COLOR),
            MathTex(r"2.\ \lim_{x \to a} f(x) \text{ exists}", font_size=28, color=ACCENT_COLOR),
            MathTex(r"3.\ \lim_{x \to a} f(x) = f(a)", font_size=28, color=ACCENT_COLOR)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(header, DOWN, buff=0.8)

        self.play(Write(definition[0]), run_time=2)
        self.wait(1)
        for item in definition[1:]:
            self.play(Write(item), run_time=1)
            self.wait(0.5)

        self.wait(2)
        self.play(definition.animate.scale(0.7).to_edge(LEFT, buff=0.5))

        # Show continuous vs discontinuous examples
        axes_continuous = Axes(
            x_range=[-2, 2, 1],
            y_range=[-1, 3, 1],
            x_length=4,
            y_length=3,
            axis_config={"color": AXIS_COLOR, "include_tip": False},
        ).shift(RIGHT * 3 + UP * 1)

        axes_discontinuous = Axes(
            x_range=[-2, 2, 1],
            y_range=[-1, 3, 1],
            x_length=4,
            y_length=3,
            axis_config={"color": AXIS_COLOR, "include_tip": False},
        ).shift(RIGHT * 3 + DOWN * 1.5)

        # Continuous function
        cont_graph = axes_continuous.plot(
            lambda x: x**2,
            color=FUNCTION_COLOR,
            stroke_width=4
        )
        cont_label = Text("Continuous", font_size=28, color=FUNCTION_COLOR).next_to(
            axes_continuous, UP, buff=0.2
        )

        # Discontinuous function (with a jump)
        discont_graph1 = axes_discontinuous.plot(
            lambda x: x + 1,
            color=SECONDARY_COLOR,
            stroke_width=4,
            x_range=[-2, 0]
        )
        discont_graph2 = axes_discontinuous.plot(
            lambda x: x + 2,
            color=SECONDARY_COLOR,
            stroke_width=4,
            x_range=[0, 2]
        )

        # Add open and closed circles at discontinuity
        open_circle = Circle(
            radius=0.08,
            color=SECONDARY_COLOR,
            stroke_width=3
        ).move_to(axes_discontinuous.c2p(0, 1))

        closed_circle = Dot(
            axes_discontinuous.c2p(0, 2),
            color=SECONDARY_COLOR,
            radius=0.08
        )

        discont_label = Text("Discontinuous", font_size=28, color=SECONDARY_COLOR).next_to(
            axes_discontinuous, UP, buff=0.2
        )

        # Animate
        self.play(
            Create(axes_continuous),
            Create(axes_discontinuous),
            run_time=1
        )
        self.play(
            Create(cont_graph),
            Write(cont_label),
            run_time=2
        )
        self.wait(1)
        self.play(
            Create(discont_graph1),
            Create(discont_graph2),
            Create(open_circle),
            FadeIn(closed_circle),
            Write(discont_label),
            run_time=2
        )
        self.wait(3)

        # Clear for summary
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def show_chapter_summary(self):
        """Display chapter summary."""
        summary = create_summary_box(
            "Chapter 1 Summary",
            [
                "Functions map inputs to outputs",
                "Limits describe function behavior as x approaches a value",
                "Continuity requires function value = limit value",
                "These concepts form the foundation of calculus"
            ]
        )

        self.play(FadeIn(summary, shift=UP), run_time=2)
        self.wait(4)
        self.play(FadeOut(summary), run_time=1)
