# PLAGUE GOD - Terminal RPG

A story-driven terminal-based RPG where you play as a fallen god who awakens at level 0 and must reclaim their divine power to cleanse a plague spreading across the land.

## Features

### Core Gameplay
- **Story-Driven Campaign**: Follow the tale of a dead god rising from nothing
- **RPG Progression**: Start at level 0 and level up by defeating enemies
- **Dungeon Crawling**: Clear plagued towns converted into dungeons
- **Turn-Based Combat**: Strategic combat with skills, items, and equipment

### Immersive Experience
- **Smooth Scrolling Text**: Text appears with a typing effect
- **Typing Sounds**: Audio feedback during text display (Windows)
- **Rich Narrative**: Engaging storyline and NPC dialogue

### RPG Elements
- **Character Stats**: HP, Mana, Attack, Defense
- **Leveling System**: Gain EXP, level up, unlock new skills
- **Skills System**: Unlock powerful divine abilities as you level
- **Equipment**: Collect and equip weapons and armor
- **Inventory Management**: Manage items and consumables
- **Shop System**: Buy items and equipment with gold

### World & Progression
- **Multiple Locations**: Travel between towns and dungeons
- **Plague Mechanics**: Clear plagued areas to save towns
- **NPCs & Quests**: Talk to NPCs and learn the story
- **Boss Battles**: Face powerful bosses at the end of each dungeon
- **Progressive Difficulty**: Each area gets harder

## How to Play

### Starting the Game
```bash
python plague_god.py
```

When you boot up the game, you'll see:
1. **Loading Screen** - An animated ASCII art title with a loading bar
2. **Main Menu** - Choose to start a new game, load a saved game, or quit

### Game Controls
The game uses numbered menu selections. Simply type the number of your choice and press Enter.

### Combat
During combat you can:
1. **Attack** - Basic physical attack
2. **Skills** - Use unlocked divine skills (costs mana)
3. **Items** - Use consumable items from inventory
4. **Run** - Attempt to flee from battle

### Progression Tips
- **Clear dungeons** to gain EXP and level up
- **Rest in safe areas** to restore HP and Mana
- **Buy potions** before entering dangerous areas
- **Upgrade equipment** as you earn gold
- **Unlock skills** by leveling up
- **Don't rush** into high-level areas too early

### Storyline
You are a god who fell in battle 1000 years ago. Upon awakening, you find the world consumed by a mysterious plague that has converted peaceful towns into monster-filled dungeons. Starting with no power (level 0), you must:

1. Clear **Millbrook** - A small farming village
2. Cleanse **Riverside** - A merchant town
3. Liberate **Ironforge** - A fortress city
4. Purify **Sanctum** - The holy capital
5. Destroy the **Heart of Plague** - The source of all corruption

## Game Systems

### Stats Explained
- **HP**: Health Points - when it reaches 0, you die
- **Mana**: Used to cast skills
- **Attack**: Determines damage dealt
- **Defense**: Reduces incoming damage
- **Level**: Your character's power level
- **EXP**: Experience points needed to level up

### Item Types
- **Weapons**: Increase attack power
- **Armor**: Increase defense
- **Consumables**: Restore HP or Mana

### Skills
Skills are unlocked as you level up:
- **Lv1**: Divine Strike - Extra damage attack
- **Lv2**: Healing Light - Restore HP
- **Lv4**: Smite - Devastating divine wrath
- **Lv5**: Sacred Barrier - Defensive buff
- **Lv7**: Judgment - Ultimate divine attack
- **Lv8**: Renewal - Full HP restoration
- **Lv10**: Godly Fury - Massive damage

### Enemy Types
- **Plagued Rats** - Weakest enemies
- **Infected Villagers** - Former humans
- **Plague Beasts** - Monstrous creatures
- **Corrupted Knights** - Fallen warriors
- **Plague Lords** - Powerful demons
- **Harbinger of Decay** - Final boss

## Requirements

- Python 3.6 or higher
- Windows (for typing sound effects) or any OS (sound may not work on non-Windows)

## Technical Notes

### Sound Effects
- On Windows, the game uses `winsound` for typing sound effects
- On other operating systems, sound may not work but the game is fully playable
- You can disable sound effects in the code by setting `sound_enabled = False` in the `TextDisplay` class

### Save System

The game features a comprehensive save/load system:

- **Auto-naming**: Save files are automatically named based on your character name and timestamp
- **Save Location**: Saves are stored in `~/.plague_god_saves/` (cross-platform)
- **Save Format**: JSON format for easy backup and transfer
- **Multiple Saves**: Keep multiple save files for different playthroughs
- **Load Menu**: View all your saves with character level, location, and timestamp

#### How to Save
During gameplay, select the "Save Game" option from the main menu to save your progress.

#### How to Load
From the main menu, select "Load Game" to see all available saves. Choose the one you want to continue.

#### What Gets Saved
- Character stats (HP, Mana, Level, EXP)
- All equipment and inventory items
- Unlocked skills
- Gold
- Current location
- All cleared dungeons
- Quest progress

## Tips for Success

1. **Talk to NPCs** at the Shrine to learn the story
2. **Don't skip encounters** - you need EXP to level up
3. **Keep health potions** in your inventory at all times
4. **Upgrade equipment** regularly from shops
5. **Rest before dungeons** to ensure full HP/Mana
6. **Use skills wisely** - mana is limited during dungeons
7. **Check level requirements** before entering new areas

## Credits

Created as a terminal-based RPG adventure with smooth scrolling text and immersive gameplay.

Enjoy your journey from fallen god to divine savior!
