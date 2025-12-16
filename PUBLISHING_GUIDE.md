# How to Publish Plague God

## Option 1: GitHub (Recommended for Open Source)

### Steps:
1. **Create a GitHub account** at https://github.com
2. **Create a new repository** called "plague-god"
3. **Upload your files**:
   ```bash
   cd "C:\Users\timem\.local\bin"
   git init
   git add plague_god.py PLAGUE_GOD_README.md
   git commit -m "Initial commit: Plague God RPG"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/plague-god.git
   git push -u origin main
   ```

### Share link:
```
https://github.com/YOUR_USERNAME/plague-god
```

### Users install with:
```bash
git clone https://github.com/YOUR_USERNAME/plague-god.git
cd plague-god
python plague_god.py
```

---

## Option 2: itch.io (Best for Gamers)

itch.io is a popular indie game platform perfect for distributing games.

### Steps:
1. **Create account** at https://itch.io
2. **Create a new project**
3. **Upload your game** as a .zip file
4. **Set it as "Free" or "Pay What You Want"**
5. **Publish!**

### Before uploading, create a distributable package:

#### For Windows Users:
Create a standalone executable using PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile --name "PlagueGod" plague_god.py
```

This creates `PlagueGod.exe` in the `dist/` folder.

#### Package it:
1. Create a folder called `PlagueGod-v1.0`
2. Add:
   - `PlagueGod.exe` (or the Python script)
   - `PLAGUE_GOD_README.md`
   - `LICENSE.txt` (optional)
3. Zip it: `PlagueGod-v1.0.zip`
4. Upload to itch.io

### Share link:
```
https://YOUR_USERNAME.itch.io/plague-god
```

---

## Option 3: PyPI (Python Package Index)

Publish as an installable Python package.

### Setup:
Create these additional files:

**setup.py:**
```python
from setuptools import setup

setup(
    name="plague-god",
    version="1.0.0",
    description="A story-driven terminal RPG",
    author="Your Name",
    py_modules=["plague_god"],
    entry_points={
        'console_scripts': [
            'plague-god=plague_god:main',
        ],
    },
    python_requires='>=3.6',
)
```

**pyproject.toml:**
```toml
[build-system]
requires = ["setuptools>=42", "wheel"]
build-backend = "setuptools.build_meta"
```

### Publish:
```bash
pip install build twine
python -m build
twine upload dist/*
```

### Users install with:
```bash
pip install plague-god
plague-god
```

### Share link:
```
https://pypi.org/project/plague-god/
```

---

## Option 4: Replit (Play in Browser)

Replit lets people play your game directly in their browser!

### Steps:
1. Go to https://replit.com
2. Create a new Repl → Choose "Python"
3. Upload `plague_god.py`
4. Click "Run"
5. Click "Share" → Get the link

### Share link:
```
https://replit.com/@YOUR_USERNAME/plague-god
```

**Pros:** No installation needed, works in browser
**Cons:** Typing effects and sound may not work perfectly

---

## Option 5: Create Executables for Multiple Platforms

Make standalone executables that run without Python installed.

### Using PyInstaller:

**For Windows:**
```bash
pyinstaller --onefile --console --name "PlagueGod" plague_god.py
```

**For Mac/Linux:**
```bash
pyinstaller --onefile --name "plague-god" plague_god.py
```

### Using Nuitka (Better performance):
```bash
pip install nuitka
python -m nuitka --onefile --follow-imports plague_god.py
```

### Distribution:
Upload executables to:
- GitHub Releases
- itch.io
- Your own website
- Google Drive / Dropbox

---

## Option 6: Host Your Own Download Site

### Quick setup with GitHub Pages:

1. **Create repository** on GitHub
2. **Enable GitHub Pages** in repository settings
3. **Create index.html:**

```html
<!DOCTYPE html>
<html>
<head>
    <title>Plague God - Terminal RPG</title>
    <style>
        body {
            font-family: monospace;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: #1a1a1a;
            color: #00ff00;
        }
        h1 { color: #ff6600; }
        a { color: #00ffff; }
        .download-btn {
            background: #00ff00;
            color: #000;
            padding: 15px 30px;
            text-decoration: none;
            display: inline-block;
            margin: 10px;
            border-radius: 5px;
        }
    </style>
</head>
<body>
    <h1>PLAGUE GOD</h1>
    <p>A story-driven terminal RPG of divine resurrection</p>

    <h2>Download</h2>
    <a href="releases/PlagueGod-Windows.zip" class="download-btn">Windows</a>
    <a href="releases/PlagueGod-Mac.zip" class="download-btn">Mac</a>
    <a href="releases/PlagueGod-Linux.zip" class="download-btn">Linux</a>

    <h2>Features</h2>
    <ul>
        <li>Story-driven campaign</li>
        <li>RPG progression and leveling</li>
        <li>Dungeon crawling</li>
        <li>Save/Load system</li>
        <li>Smooth scrolling text with typing sounds</li>
    </ul>

    <h2>How to Play</h2>
    <p><strong>Python Users:</strong></p>
    <pre>git clone https://github.com/YOUR_USERNAME/plague-god.git
cd plague-god
python plague_god.py</pre>

    <p><strong>Windows:</strong> Download, extract, run PlagueGod.exe</p>

    <h2>Screenshots</h2>
    <pre>
╔═══════════════════════════════════════════════════════════╗
║   ██████╗ ██╗      █████╗  ██████╗ ██╗   ██╗███████╗    ║
║   ██╔══██╗██║     ██╔══██╗██╔════╝ ██║   ██║██╔════╝    ║
║   ██████╔╝██║     ███████║██║  ███╗██║   ██║█████╗      ║
║   ██╔═══╝ ██║     ██╔══██║██║   ██║██║   ██║██╔══╝      ║
║   ██║     ███████╗██║  ██║╚██████╔╝╚██████╔╝███████╗    ║
║   ╚═╝     ╚══════╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚══════╝    ║
╚═══════════════════════════════════════════════════════════╝
    </pre>
</body>
</html>
```

4. **Push to GitHub**
5. **Share link:**
```
https://YOUR_USERNAME.github.io/plague-god/
```

---

## Recommended Distribution Strategy

**For Maximum Reach:**

1. **Host code on GitHub** (for developers and contributors)
2. **Publish to itch.io** (for gamers who want easy downloads)
3. **Create Replit version** (for people who want to try it instantly)

### Links to share:
- **Source Code:** https://github.com/YOUR_USERNAME/plague-god
- **Download Game:** https://YOUR_USERNAME.itch.io/plague-god
- **Play in Browser:** https://replit.com/@YOUR_USERNAME/plague-god

---

## Before Publishing - Add These Files

### LICENSE (MIT License recommended):
```
MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...
```

### .gitignore:
```
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.so
*.egg-info/
dist/
build/
.vscode/
.idea/
*.sav
.plague_god_saves/
```

### requirements.txt (if needed):
```
# No external dependencies required
# Python 3.6+ built-in libraries only
```

---

## Marketing Your Game

### Social Media:
- Post on Reddit: r/incremental_games, r/python, r/gaming
- Twitter/X with hashtags: #indiegame #gamedev #pythongame
- Discord game dev communities

### Game Description Template:
```
🎮 PLAGUE GOD - Terminal RPG

You are a fallen god, awakening at level 0 after a thousand years of death.
The world has been consumed by plague. Reclaim your divine power and save
the land in this story-driven terminal RPG.

✨ Features:
- Story-driven campaign with NPCs and quests
- Classic RPG progression (leveling, skills, equipment)
- Dungeon crawling with boss battles
- Save/Load system
- Smooth scrolling text with typing effects
- 5 unique locations to cleanse
- Multiple enemy types and challenges

💻 Free and open source!
Play in your terminal - Python required or download standalone executable.
```

---

## Quick Start Guide

**Easiest path to share a link:**

1. **Upload to GitHub** (15 minutes)
   - Create repo
   - Upload plague_god.py
   - Share: github.com/username/plague-god

2. **Or use Replit** (5 minutes)
   - Create repl
   - Paste code
   - Share: replit.com/@username/plague-god

Choose based on your audience:
- **Developers** → GitHub
- **Gamers** → itch.io with executable
- **Quick demo** → Replit
