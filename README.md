# 📊 Calculus YouTube Video Series

An animated educational video series on calculus, created with [Manim Community](https://www.manim.community/). This project covers the fundamental concepts of calculus through clear explanations and visual animations.

## 🎥 What's Included

This video series covers:

1. **Chapter 1: Limits, Functions, and Continuity**
   - Introduction to functions
   - Understanding limits with concrete examples
   - Continuity and discontinuity

2. **Chapter 2: Differential Calculus**
   - What derivatives measure (rates of change)
   - Geometric interpretation (tangent lines)
   - Derivative rules (power, sum, product, chain)
   - Worked examples

3. **Chapter 3: Integral Calculus**
   - Understanding integrals (accumulation and area)
   - Geometric interpretation (area under curves)
   - Fundamental Theorem of Calculus
   - Integration examples

## 📁 Project Structure

```
calculus-video/
├── README.md                    # This file - your guide!
├── requirements.txt             # Python dependencies
├── manim.cfg                    # Manim configuration
├── calculus_video.py            # Main video file (start here!)
│
├── chapters/                    # Individual chapter scenes
│   ├── __init__.py
│   ├── chapter1_limits.py       # Chapter 1: Limits & Continuity
│   ├── chapter2_derivatives.py  # Chapter 2: Derivatives
│   └── chapter3_integrals.py    # Chapter 3: Integrals
│
├── utils/                       # Utility functions
│   ├── __init__.py
│   ├── colors.py                # Color scheme (customize here!)
│   └── transitions.py           # Transition effects
│
├── assets/                      # Place custom images/fonts here
│
└── media/                       # Generated videos appear here
    └── videos/
        └── calculus_video/
            └── 1080p60/         # Your rendered videos!
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- FFmpeg (for video rendering)

### Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**

```bash
pip install -r requirements.txt
```

This will install:
- Manim Community (the animation engine)
- NumPy (for mathematical operations)
- SciPy (for advanced math functions)

3. **Install FFmpeg** (if not already installed):

**On Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**On macOS:**
```bash
brew install ffmpeg
```

**On Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.

### Verify Installation

Test that Manim is installed correctly:

```bash
manim --version
```

You should see the Manim version information.

## 🎬 Rendering Videos

### Render the Complete Video Series

To render all chapters in one go (high quality, 1080p60):

```bash
manim -pqh calculus_video.py CalculusVideoSeries
```

**Note:** This will take several minutes depending on your computer!

### Render Individual Scenes

For faster iteration, render individual parts:

**Opening animation:**
```bash
manim -pqh calculus_video.py OpeningScene
```

**Individual chapters:**
```bash
manim -pqh calculus_video.py Chapter1Scene
manim -pqh calculus_video.py Chapter2Scene
manim -pqh calculus_video.py Chapter3Scene
```

**Quick preview (low quality, faster):**
```bash
manim -pql calculus_video.py PreviewChapter1
```

### Quality Settings

Manim offers different quality levels:

| Flag | Quality | Resolution | FPS | Use Case |
|------|---------|------------|-----|----------|
| `-ql` | Low | 480p | 15 | Quick previews |
| `-qm` | Medium | 720p | 30 | Testing |
| `-qh` | High | 1080p | 60 | Final video (recommended) |
| `-qk` | 4K | 2160p | 60 | Professional output |

**Additional flags:**
- `-p` - Preview the video after rendering
- `-s` - Show the last frame only (very fast for testing)
- `-a` - Render all scenes in the file

### Examples

```bash
# Quick preview of Chapter 2 (low quality, auto-play)
manim -pql calculus_video.py Chapter2Scene

# High quality Chapter 1, no preview
manim -qh calculus_video.py Chapter1Scene

# Render opening in 4K
manim -pqk calculus_video.py OpeningScene

# Show last frame only (instant, for testing)
manim -s calculus_video.py Chapter1Scene
```

## 🎨 Customization Guide

### 1. Customizing Colors

Edit `utils/colors.py` to change the color scheme:

```python
# Change these to your brand colors!
PRIMARY_COLOR = "#3498db"      # Main titles and concepts
SECONDARY_COLOR = "#e74c3c"    # Emphasis
ACCENT_COLOR = "#f39c12"       # Highlights
FUNCTION_COLOR = "#2ecc71"     # Function graphs
DERIVATIVE_COLOR = "#9b59b6"   # Derivative illustrations
INTEGRAL_COLOR = "#1abc9c"     # Integral visualizations
```

**Tip:** Use hex color codes from tools like [coolors.co](https://coolors.co/) or [color.adobe.com](https://color.adobe.com/).

### 2. Customizing the Opening Animation

Edit the `OpeningScene` class in `calculus_video.py`:

**Change the title:**
```python
title = Text(
    "Your Channel Name Presents",  # ← Change this!
    font_size=72,
    color=PRIMARY_COLOR,
    weight=BOLD
)
```

**Add your logo:**
```python
# Add after the title
logo = ImageMobject("assets/your_logo.png")
logo.scale(0.5)  # Adjust size
logo.to_edge(UP)  # Position it

self.play(FadeIn(logo), run_time=1)
```

**Customize topics list:**
```python
topics = VGroup(
    Text("• Your First Point", font_size=32, color=TEXT_COLOR),
    Text("• Your Second Point", font_size=32, color=TEXT_COLOR),
    # Add more as needed
).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
```

### 3. Adjusting Animation Speed

Each animation has a `run_time` parameter you can adjust:

```python
# Slower (2 seconds)
self.play(Write(text), run_time=2)

# Faster (0.5 seconds)
self.play(Write(text), run_time=0.5)

# Pause between animations
self.wait(2)  # Wait 2 seconds
```

### 4. Modifying Content

Each chapter is in its own file. To add or modify content:

1. Open the chapter file (e.g., `chapters/chapter1_limits.py`)
2. Find the section you want to modify
3. Edit the text, equations, or animations
4. Save and re-render

**Example - Adding a new example to Chapter 1:**

```python
def my_new_example(self):
    """My custom example."""
    # Your code here
    title = Text("My New Example", font_size=48, color=EXAMPLE_COLOR)
    self.play(Write(title))
    # ... more animations

# Then call it in construct():
def construct(self):
    # ... existing code
    self.my_new_example()  # Add this line
```

### 5. Adding Your Branding

**In the closing scene:**

Edit `ClosingScene` in `calculus_video.py`:

```python
# Add social media handles
social = VGroup(
    Text("📺 YouTube: @YourChannel", font_size=28, color=TEXT_COLOR),
    Text("🐦 Twitter: @YourHandle", font_size=28, color=TEXT_COLOR),
    Text("📧 contact@youremail.com", font_size=28, color=TEXT_COLOR)
).arrange(DOWN, aligned_edge=LEFT, buff=0.3)

self.play(FadeIn(social, shift=UP), run_time=2)
```

## 📐 Understanding the Code Structure

### Scene Hierarchy

Every animation in Manim is a "Scene". Here's how they're organized:

```
Scene (base class from Manim)
  ├── OpeningScene (our opening animation)
  ├── Chapter1Limits (inherits from Scene)
  ├── Chapter2Derivatives
  ├── Chapter3Integrals
  └── ClosingScene
```

### Anatomy of a Scene

```python
class MyScene(Scene):
    def construct(self):
        # This method is called automatically
        # Put all your animations here

        # 1. Create objects (Mobjects)
        text = Text("Hello", font_size=48, color=PRIMARY_COLOR)
        circle = Circle(radius=1, color=BLUE)

        # 2. Animate them
        self.play(Write(text))           # Write text
        self.play(Create(circle))        # Draw circle
        self.play(circle.animate.shift(RIGHT))  # Move circle

        # 3. Wait and cleanup
        self.wait(2)                     # Pause for 2 seconds
        self.play(FadeOut(text), FadeOut(circle))
```

### Common Manim Objects (Mobjects)

- **Text**: Regular text
- **MathTex**: LaTeX mathematical notation
- **Axes**: Coordinate system
- **Dot**: A point
- **Line**: A line segment
- **Circle, Rectangle**: Shapes
- **VGroup**: Group multiple objects together

### Common Animations

- **Write()**: Write text gradually
- **Create()**: Draw shapes
- **FadeIn() / FadeOut()**: Fade in/out
- **Transform()**: Morph one object into another
- **.animate**: Smooth property changes (position, scale, color)

## 🎓 Best Practices

### 1. Test Frequently with Low Quality

While developing, use `-ql` for fast previews:

```bash
manim -pql calculus_video.py Chapter1Scene
```

Only render in high quality when you're satisfied with the content.

### 2. Work on One Section at a Time

Instead of rendering the entire video, focus on one section:

```python
# Comment out other sections during development
def construct(self):
    # self.intro_to_functions()
    self.intro_to_limits()  # Only render this
    # self.limit_example()
```

### 3. Use the -s Flag for Quick Tests

To see the final frame without rendering the animation:

```bash
manim -s calculus_video.py Chapter1Scene
```

This is instant and great for checking layout!

### 4. Organize Large Scenes

Break complex scenes into smaller methods:

```python
class MyChapter(Scene):
    def construct(self):
        self.intro()
        self.example_1()
        self.example_2()
        self.summary()

    def intro(self):
        # Introduction animations

    def example_1(self):
        # First example

    # etc.
```

### 5. Version Control

Save different versions of your animations:

```bash
git add .
git commit -m "Add derivative examples"
```

### 6. Performance Tips

- Clear objects you no longer need: `self.play(FadeOut(obj))`
- Don't create too many objects at once
- Use `run_time=0.5` or lower for faster transitions when needed

## 🔧 Troubleshooting

### "manim: command not found"

**Solution:** Make sure you installed manim and it's in your PATH:
```bash
pip install manim
```

If still not working, try:
```bash
python -m manim --version
```

### "No module named 'manim'"

**Solution:** Install requirements:
```bash
pip install -r requirements.txt
```

### Video won't play / shows errors

**Solution:** Install FFmpeg:
- Ubuntu: `sudo apt install ffmpeg`
- macOS: `brew install ffmpeg`
- Windows: Download from ffmpeg.org

### "ImportError" in chapter files

**Solution:** Make sure you're running from the project root directory:
```bash
cd /path/to/calculus-video
manim -pqh calculus_video.py Chapter1Scene
```

### Rendering is very slow

**Solutions:**
1. Use lower quality for testing: `-ql` instead of `-qh`
2. Reduce `run_time` in animations
3. Use `-s` flag to see final frame without rendering animation
4. Close other applications to free up CPU

### Colors don't look right

Make sure you're importing colors correctly:
```python
from utils.colors import *
```

And check that color values in `utils/colors.py` are valid hex codes.

## 📚 Learning Resources

### Manim Documentation

- [Official Manim Community Docs](https://docs.manim.community/)
- [Manim Community GitHub](https://github.com/ManimCommunity/manim)
- [Example Gallery](https://docs.manim.community/en/stable/examples.html)

### Tutorials

- [Manim Tutorial by Theorem of Beethoven](https://www.youtube.com/watch?v=rUsUrbWb2D4)
- [Manim Community Tutorial](https://docs.manim.community/en/stable/tutorials/quickstart.html)
- [3Blue1Brown's original videos](https://www.youtube.com/c/3blue1brown) (inspiration!)

### Getting Help

- [Manim Discord Server](https://discord.gg/manimcommunity)
- [Manim Community Reddit](https://www.reddit.com/r/manim/)
- [Stack Overflow - manim tag](https://stackoverflow.com/questions/tagged/manim)

## 🎯 Next Steps

Now that you have a working calculus video series, here are some ideas to expand:

1. **Add More Examples**: Include practice problems in each chapter
2. **Create More Videos**: Cover additional topics like:
   - Multivariable calculus
   - Differential equations
   - Applications of calculus
3. **Add Narration**: Use text-to-speech or record your voice
4. **Interactive Elements**: Add quiz sections
5. **Improve Visuals**: Add background music, better transitions
6. **Publish**: Upload to YouTube and share with students!

## 🤝 Contributing

Feel free to:
- Add more examples
- Improve animations
- Fix bugs
- Suggest new features

## 📄 License

This project is open source and available for educational purposes.

## 🌟 Credits

Created with [Manim Community](https://www.manim.community/), the amazing animation engine for explanatory math videos.

Inspired by [3Blue1Brown](https://www.youtube.com/c/3blue1brown).

---

**Happy animating! If you create something cool with this, I'd love to see it! 🚀**