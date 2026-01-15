# 🚀 Quick Start Guide - Absolute Beginner Edition

New to Manim and video creation? No problem! This guide will get you started in 10 minutes.

## Step 1: Install Everything (5 minutes)

### Install Python

Check if you have Python installed:
```bash
python --version
```

If you see "Python 3.8" or higher, you're good! If not, download from [python.org](https://www.python.org/downloads/).

### Install the Project

1. Open a terminal/command prompt
2. Navigate to this folder:
```bash
cd /path/to/calculus-video
```

3. Install the required packages:
```bash
pip install -r requirements.txt
```

This might take a few minutes. Be patient!

### Install FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Linux:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Windows:**
- Download from [ffmpeg.org](https://ffmpeg.org/download.html)
- Add to your system PATH ([tutorial here](https://www.wikihow.com/Install-FFmpeg-on-Windows))

## Step 2: Test It Works (2 minutes)

Let's render a quick preview to make sure everything works:

```bash
manim -pql calculus_video.py OpeningScene
```

**What this does:**
- `-p` = Preview the video when done
- `-q` = Quality setting
- `l` = Low quality (fast for testing)
- `OpeningScene` = Which scene to render

If you see a video playing with "Calculus Explained", congratulations! Everything works!

## Step 3: Make Your First Edit (3 minutes)

Let's customize the opening title with your name!

1. Open `calculus_video.py` in any text editor
2. Find this line (around line 37):
```python
title = Text(
    "Calculus Explained",  # ← This is what you'll change!
```

3. Change it to:
```python
title = Text(
    "Math with [Your Name]",  # ← Put your name here!
```

4. Save the file

5. Render it again:
```bash
manim -pql calculus_video.py OpeningScene
```

6. Watch your personalized opening!

## Common Commands Cheat Sheet

```bash
# Preview opening (fast, low quality)
manim -pql calculus_video.py OpeningScene

# Preview Chapter 1 (fast, low quality)
manim -pql calculus_video.py PreviewChapter1

# Preview Chapter 2 (fast, low quality)
manim -pql calculus_video.py PreviewChapter2

# Preview Chapter 3 (fast, low quality)
manim -pql calculus_video.py PreviewChapter3

# Render opening in HIGH QUALITY (slow, for final video)
manim -pqh calculus_video.py OpeningScene

# Render Chapter 1 in HIGH QUALITY
manim -pqh calculus_video.py Chapter1Scene

# Render EVERYTHING (this will take a while!)
manim -pqh calculus_video.py CalculusVideoSeries
```

## What Each Quality Level Means

| Command | Speed | Quality | When to Use |
|---------|-------|---------|-------------|
| `-ql` | Fast | 480p | Testing & previews |
| `-qm` | Medium | 720p | Checking before final |
| `-qh` | Slow | 1080p | Final video for YouTube |
| `-qk` | Very Slow | 4K | Professional output |

**Pro tip:** Always use `-ql` while editing. Only use `-qh` when you're ready to export!

## Understanding the File Structure

```
calculus_video.py          ← Main file - customize opening/closing here
chapters/
  ├── chapter1_limits.py     ← Edit Chapter 1 content here
  ├── chapter2_derivatives.py ← Edit Chapter 2 content here
  └── chapter3_integrals.py   ← Edit Chapter 3 content here
utils/
  ├── colors.py              ← Change colors here
  └── transitions.py         ← Transition effects (advanced)
```

## Easy Customizations

### Change Colors

Edit `utils/colors.py`:
```python
PRIMARY_COLOR = "#FF6B6B"    # Try this red!
SECONDARY_COLOR = "#4ECDC4"  # Try this teal!
```

### Change Animation Speed

In any chapter file, find `run_time` and change it:
```python
# Slower (2 seconds)
self.play(Write(text), run_time=2)

# Faster (0.5 seconds)
self.play(Write(text), run_time=0.5)
```

### Add a Pause

```python
self.wait(3)  # Pause for 3 seconds
```

## Troubleshooting

### "Command not found: manim"

Try:
```bash
python -m manim -pql calculus_video.py OpeningScene
```

### Video doesn't play

Make sure FFmpeg is installed:
```bash
ffmpeg -version
```

### "ModuleNotFoundError"

Install requirements again:
```bash
pip install -r requirements.txt
```

### Still stuck?

Check the full [README.md](README.md) for detailed troubleshooting!

## Next Steps

Once you're comfortable:

1. Read the full [README.md](README.md) for advanced customization
2. Check out the [Manim documentation](https://docs.manim.community/)
3. Watch [3Blue1Brown videos](https://www.youtube.com/c/3blue1brown) for inspiration
4. Experiment and have fun!

## Quick Reference Card

**Save this for later!**

```bash
# Fast preview of opening
manim -pql calculus_video.py OpeningScene

# Fast preview of chapter
manim -pql calculus_video.py PreviewChapter1

# High quality final render
manim -pqh calculus_video.py OpeningScene

# See last frame only (instant!)
manim -s calculus_video.py OpeningScene
```

**Files to customize:**
- `calculus_video.py` → Opening & closing
- `utils/colors.py` → Color scheme
- `chapters/chapter1_limits.py` → Chapter 1 content
- `chapters/chapter2_derivatives.py` → Chapter 2 content
- `chapters/chapter3_integrals.py` → Chapter 3 content

---

**You're all set! Have fun creating amazing math videos! 🎉**
