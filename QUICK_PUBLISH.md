# Quick Publishing Guide - Copy/Paste Commands

## 🚀 Fastest Way to Share (Choose One)

### Option A: GitHub (2 minutes)
```bash
# 1. Create repo at github.com/new
# 2. Run these commands:

cd "C:\Users\timem\.local\bin"
git init
git add plague_god.py PLAGUE_GOD_README.md LICENSE .gitignore
git commit -m "Add Plague God RPG"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/plague-god.git
git push -u origin main
```

**Share this link:** `https://github.com/YOUR_USERNAME/plague-god`

People install with:
```bash
git clone https://github.com/YOUR_USERNAME/plague-god.git
cd plague-god
python plague_god.py
```

---

### Option B: Replit (1 minute - Easiest!)
1. Go to https://replit.com
2. Click "Create Repl"
3. Choose "Python"
4. Name it "plague-god"
5. Delete the default code
6. Copy/paste entire `plague_god.py` content
7. Click "Run"
8. Click "Share" button

**Share this link:** `https://replit.com/@YOUR_USERNAME/plague-god`

People can play instantly in browser!

---

### Option C: itch.io (For Gamers)

#### Step 1: Build Executable
**Windows:**
```bash
cd "C:\Users\timem\.local\bin"
build_executable.bat
```

**Mac/Linux:**
```bash
cd ~/.local/bin
chmod +x build_executable.sh
./build_executable.sh
```

#### Step 2: Package Files
Create a folder called `PlagueGod-v1.0` with:
- `PlagueGod.exe` (or `plague-god` on Mac/Linux) from `dist/` folder
- `PLAGUE_GOD_README.md`
- `LICENSE`

Zip it up.

#### Step 3: Upload
1. Go to https://itch.io/game/new
2. Fill out:
   - **Title:** Plague God
   - **Project URL:** plague-god
   - **Classification:** Games
   - **Kind:** Downloadable
3. Upload your ZIP file
4. Set pricing (Free recommended)
5. Click "Save & view page"

**Share this link:** `https://YOUR_USERNAME.itch.io/plague-god`

---

## 📦 Publishing to PyPI (For pip install)

```bash
# 1. Install tools
pip install build twine

# 2. Update setup.py with your info (name, email, GitHub URL)

# 3. Build package
cd "C:\Users\timem\.local\bin"
python -m build

# 4. Upload to PyPI (you'll need a PyPI account)
twine upload dist/*
```

**Share this link:** `https://pypi.org/project/plague-god/`

People install with:
```bash
pip install plague-god
plague-god
```

---

## 🌐 Create Landing Page (GitHub Pages)

```bash
# 1. Upload to GitHub first (see Option A above)

# 2. Add the HTML page
cd "C:\Users\timem\.local\bin"
git add index.html
git commit -m "Add landing page"
git push

# 3. Enable GitHub Pages
# Go to: https://github.com/YOUR_USERNAME/plague-god/settings/pages
# Source: Deploy from a branch
# Branch: main
# Folder: / (root)
# Click Save

# Wait 1-2 minutes for deployment
```

**Share this link:** `https://YOUR_USERNAME.github.io/plague-god/`

---

## ✅ Before Publishing Checklist

### Update These Files:
- [ ] `setup.py` - Add your name, email, GitHub URL
- [ ] `LICENSE` - Add your name and year
- [ ] `index.html` - Replace `YOUR_USERNAME` with your actual username
- [ ] `PLAGUE_GOD_README.md` - Add your contact info (optional)

### Test:
- [ ] Game runs without errors
- [ ] Save/load works
- [ ] All features work as expected

### Optional Improvements:
- [ ] Add screenshots to README
- [ ] Create a gameplay video
- [ ] Add more detailed documentation
- [ ] Create a CHANGELOG.md file

---

## 📣 Marketing Your Game

### Post on Reddit:
```
Title: [Release] Plague God - A story-driven terminal RPG where you're a fallen god starting at level 0

I made a terminal-based RPG where you play as a fallen god who awakens after 1000 years at level 0. You need to reclaim your divine power and cleanse a plague from the land.

Features:
- Story-driven campaign
- Classic RPG mechanics (leveling, skills, equipment)
- Dungeon crawling with boss battles
- Save/load system
- Smooth text animations

It's free and open source! [link]
```

**Best subreddits:**
- r/incremental_games
- r/python
- r/terminal_porn
- r/commandline
- r/gamedev (Saturday self-promotion thread)

### Tweet Template:
```
🎮 Just released Plague God - a terminal RPG!

You're a fallen god starting at level 0
Reclaim your power & save the world

✨ Story-driven gameplay
⚔️ Dungeon crawling
💾 Save system
🆓 Free & open source

Play in your terminal!

#gamedev #indiegame #python
[link]
```

### Discord Communities:
- Python Discord
- r/gamedev Discord
- Indie game dev servers

---

## 🎯 Recommended Multi-Platform Strategy

**Do all three for maximum reach:**

1. **GitHub** (for developers)
   - Share source code
   - Accept contributions
   - Issue tracking

2. **itch.io** (for gamers)
   - Easy downloads
   - Gaming community
   - Optional tips/donations

3. **Replit** (for quick demos)
   - Instant play
   - No installation
   - Perfect for "try before download"

### Your link collection:
```
🎮 Play Now: https://replit.com/@YOUR_USERNAME/plague-god
📥 Download: https://YOUR_USERNAME.itch.io/plague-god
💻 Source Code: https://github.com/YOUR_USERNAME/plague-god
🌐 Website: https://YOUR_USERNAME.github.io/plague-god
```

---

## 🔧 Troubleshooting

**"git: command not found"**
- Download Git: https://git-scm.com/downloads

**PyInstaller build errors:**
```bash
pip install --upgrade pyinstaller
# Then try building again
```

**Can't push to GitHub:**
```bash
# Set up Git credentials first
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

**itch.io upload fails:**
- Make sure ZIP file is under 1GB
- Try uploading through browser instead of butler

---

## 📞 Need Help?

- GitHub Issues: Create an issue in your repo
- Discord: Join Python or gamedev servers
- Reddit: Post in r/learnpython for help

---

**Remember to replace `YOUR_USERNAME` with your actual username everywhere!**
