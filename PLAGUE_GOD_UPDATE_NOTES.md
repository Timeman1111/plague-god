# Plague God - Update Notes

## New Features Added

### 1. Loading Screen
When you first boot up the game, you'll see an impressive loading screen featuring:
- **ASCII Art Title**: Large "PLAGUE GOD" logo in ASCII art
- **Animated Loading Bar**: Progress bar that fills from 0% to 100%
- **Loading Text**: "INITIALIZING" text with typing animation
- **Subtitle**: "A Terminal RPG of Divine Resurrection"

The loading screen provides a professional, polished first impression and sets the tone for the game.

### 2. Main Menu System
A new main menu appears after the loading screen with three options:
- **New Game**: Start a fresh adventure
- **Load Game**: Continue from a saved game
- **Quit**: Exit the game

This replaces the old system where the game immediately started.

### 3. Comprehensive Save/Load System

#### Save System Features
- **Automatic Save File Naming**: Files are named `{CharacterName}_{Timestamp}.sav`
- **Cross-Platform Save Location**: `~/.plague_god_saves/` directory
- **JSON Format**: Easy to read, backup, and transfer
- **Full State Preservation**: Everything is saved including:
  - Character name, level, EXP, and stats
  - Current HP and Mana
  - All equipped items (weapon and armor)
  - Complete inventory with all items
  - All unlocked skills
  - Gold amount
  - Current location
  - All cleared dungeons
  - Quest progress

#### Load System Features
- **Save File Browser**: View all available saves sorted by date (newest first)
- **Save File Preview**: Each save shows:
  - Character name and level
  - Current location
  - Save date and time
- **Error Handling**: Corrupted saves are detected and labeled
- **Easy Navigation**: Number-based selection or return to main menu

#### In-Game Saving
- New "Save Game" option added to the main game menu
- Can save anytime outside of combat
- Confirmation message when save succeeds
- Overwrites the same save file for the current playthrough

### 4. Enhanced Game Classes

All game classes now support serialization:

#### Skill Class
- `to_dict()`: Convert skill to dictionary
- `from_dict()`: Recreate skill from saved data

#### Item Class
- `to_dict()`: Convert item to dictionary
- `from_dict()`: Recreate item from saved data

#### Player Class
- `to_dict()`: Convert entire player state to dictionary
- `from_dict()`: Fully restore player from saved data

#### Location Class
- `to_dict()`: Save location state (name, cleared status)
- Location restoration on load

## Technical Implementation

### File Structure
```
~/.plague_god_saves/
├── ForgottenGod_20231215_143022.sav
├── MyHero_20231215_150133.sav
└── DivineOne_20231214_203045.sav
```

### Save File Format (JSON)
```json
{
  "version": "1.0",
  "timestamp": "2023-12-15T14:30:22",
  "player": { ... complete player data ... },
  "current_location": "Shrine of Awakening",
  "locations": [ ... location states ... ]
}
```

### Dependencies Added
- `pickle`: For potential future binary saves
- `pathlib`: Cross-platform path handling
- `datetime`: Timestamp generation and formatting

## User Experience Improvements

1. **Professional First Impression**: Loading screen makes the game feel polished
2. **No Lost Progress**: Save/load system means players never lose their progress
3. **Multiple Playthroughs**: Can maintain multiple save files
4. **Easy Continuation**: Quick access to continue from where you left off
5. **Transparent Saving**: Always know when and where your game is saved

## How to Use

### Starting the Game
```bash
python plague_god.py
```

### Saving Your Game
1. During gameplay, choose "Save Game" from the menu
2. Your progress is automatically saved
3. You'll see a confirmation message

### Loading a Game
1. From the main menu, select "Load Game"
2. Browse your available saves
3. Choose the save you want to continue
4. Jump right back into your adventure

## Backward Compatibility

This update is a major version change. Previous versions did not support saving, so there are no compatibility concerns with old saves.

## Future Enhancements

Potential future improvements to the save system:
- Autosave feature
- Save file deletion from in-game menu
- Cloud save support
- Save file export/import
- Multiple save slots with descriptions

---

**Version**: 1.0
**Date**: December 15, 2023
**Features**: Loading Screen + Complete Save/Load System
