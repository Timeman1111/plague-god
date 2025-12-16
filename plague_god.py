#!/usr/bin/env python3
"""
PLAGUE GOD - A Terminal RPG
You are a fallen god, awakening at level 0.
Reclaim your power and cleanse the plague from the land.
"""

import os
import sys
import time
import random
import json
import pickle
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import platform
from datetime import datetime

# Try to import winsound for Windows, fallback to beep for cross-platform
try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False


# =============================================================================
# TEXT DISPLAY SYSTEM WITH TYPING EFFECT AND SOUNDS
# =============================================================================

class TextDisplay:
    """Handles smooth scrolling text with typing sounds"""

    def __init__(self):
        self.typing_speed = 0.03  # seconds per character
        self.sound_enabled = True
        self.is_windows = platform.system() == "Windows"

    def play_typing_sound(self):
        """Play a typing sound effect"""
        if not self.sound_enabled:
            return

        if self.is_windows and HAS_WINSOUND:
            # Quick beep for typing sound on Windows
            try:
                winsound.Beep(800, 20)  # 800 Hz for 20ms
            except:
                pass
        else:
            # Fallback: print bell character (may not work in all terminals)
            # We'll skip sound on non-Windows to avoid annoying beeps
            pass

    def type_text(self, text: str, speed: Optional[float] = None, sound: bool = True):
        """Display text with typing effect"""
        if speed is None:
            speed = self.typing_speed

        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()

            # Play sound occasionally (not every character to avoid overwhelming)
            if sound and self.sound_enabled and random.random() < 0.3:
                self.play_typing_sound()

            time.sleep(speed)

        print()  # New line at the end

    def print_slow(self, text: str, speed: Optional[float] = None):
        """Print text slowly without sound"""
        self.type_text(text, speed, sound=False)

    def print_fast(self, text: str):
        """Print text quickly"""
        self.type_text(text, speed=0.01, sound=False)

    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self, text: str):
        """Print a styled header"""
        print("\n" + "=" * 60)
        print(f"  {text.upper()}")
        print("=" * 60 + "\n")

    def print_separator(self):
        """Print a separator line"""
        print("-" * 60)

    def pause(self, message: str = "\nPress Enter to continue..."):
        """Pause and wait for user input"""
        input(message)

    def show_loading_screen(self):
        """Display animated loading screen"""
        self.clear_screen()

        # ASCII art title
        title = r"""
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║   ██████╗ ██╗      █████╗  ██████╗ ██╗   ██╗███████╗    ║
    ║   ██╔══██╗██║     ██╔══██╗██╔════╝ ██║   ██║██╔════╝    ║
    ║   ██████╔╝██║     ███████║██║  ███╗██║   ██║█████╗      ║
    ║   ██╔═══╝ ██║     ██╔══██║██║   ██║██║   ██║██╔══╝      ║
    ║   ██║     ███████╗██║  ██║╚██████╔╝╚██████╔╝███████╗    ║
    ║   ╚═╝     ╚══════╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚══════╝    ║
    ║                                                           ║
    ║                       ██████╗  ██████╗ ██████╗           ║
    ║                      ██╔════╝ ██╔═══██╗██╔══██╗          ║
    ║                      ██║  ███╗██║   ██║██║  ██║          ║
    ║                      ██║   ██║██║   ██║██║  ██║          ║
    ║                      ╚██████╔╝╚██████╔╝██████╔╝          ║
    ║                       ╚═════╝  ╚═════╝ ╚═════╝           ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
        """

        print(title)
        print("\n")
        print("              A Terminal RPG of Divine Resurrection")
        print("\n\n")

        # Loading bar animation
        print("                    ", end="")
        loading_text = "INITIALIZING"
        for char in loading_text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.1)

        print("\n\n                    ", end="")
        bar_length = 30
        for i in range(bar_length + 1):
            percent = int((i / bar_length) * 100)
            filled = '█' * i
            empty = '░' * (bar_length - i)
            sys.stdout.write(f'\r                    [{filled}{empty}] {percent}%')
            sys.stdout.flush()
            time.sleep(0.05)

        print("\n\n")
        time.sleep(0.5)


# =============================================================================
# PLAYER CHARACTER SYSTEM
# =============================================================================

class Skill:
    """Represents a player skill"""

    def __init__(self, name: str, description: str, damage: int, mana_cost: int,
                 level_required: int, skill_type: str = "attack"):
        self.name = name
        self.description = description
        self.damage = damage
        self.mana_cost = mana_cost
        self.level_required = level_required
        self.skill_type = skill_type  # attack, heal, buff

    def can_use(self, player) -> bool:
        """Check if player can use this skill"""
        return player.level >= self.level_required and player.mana >= self.mana_cost

    def to_dict(self) -> Dict:
        """Convert skill to dictionary for saving"""
        return {
            'name': self.name,
            'description': self.description,
            'damage': self.damage,
            'mana_cost': self.mana_cost,
            'level_required': self.level_required,
            'skill_type': self.skill_type
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Skill':
        """Create skill from dictionary"""
        return Skill(
            data['name'], data['description'], data['damage'],
            data['mana_cost'], data['level_required'], data['skill_type']
        )

    def __str__(self):
        return f"{self.name} (Lv{self.level_required}) - {self.description} [Cost: {self.mana_cost} MP]"


class Item:
    """Represents an item"""

    def __init__(self, name: str, description: str, item_type: str,
                 value: int, effect: int = 0, level_required: int = 0):
        self.name = name
        self.description = description
        self.item_type = item_type  # weapon, armor, consumable
        self.value = value
        self.effect = effect  # damage for weapons, defense for armor, heal for consumables
        self.level_required = level_required

    def to_dict(self) -> Dict:
        """Convert item to dictionary for saving"""
        return {
            'name': self.name,
            'description': self.description,
            'item_type': self.item_type,
            'value': self.value,
            'effect': self.effect,
            'level_required': self.level_required
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Item':
        """Create item from dictionary"""
        return Item(
            data['name'], data['description'], data['item_type'],
            data['value'], data['effect'], data['level_required']
        )

    def __str__(self):
        if self.item_type == "weapon":
            return f"{self.name} - {self.description} [ATK +{self.effect}] (Value: {self.value}g)"
        elif self.item_type == "armor":
            return f"{self.name} - {self.description} [DEF +{self.effect}] (Value: {self.value}g)"
        else:
            return f"{self.name} - {self.description} [Effect: {self.effect}] (Value: {self.value}g)"


class Player:
    """The player character - a fallen god"""

    def __init__(self, name: str = "Forgotten God"):
        self.name = name
        self.level = 0
        self.exp = 0
        self.exp_to_next = 100

        # Stats
        self.max_hp = 50
        self.hp = 50
        self.max_mana = 20
        self.mana = 20
        self.base_attack = 5
        self.base_defense = 2

        # Equipment and inventory
        self.weapon: Optional[Item] = None
        self.armor: Optional[Item] = None
        self.inventory: List[Item] = []
        self.gold = 50

        # Skills
        self.skills: List[Skill] = []
        self.unlocked_skills: List[Skill] = []

        # Progress
        self.cleared_towns: List[str] = []
        self.active_quests: List[Dict] = []
        self.completed_quests: List[str] = []

    @property
    def attack(self) -> int:
        """Total attack with weapon bonus"""
        weapon_bonus = self.weapon.effect if self.weapon else 0
        return self.base_attack + weapon_bonus + (self.level * 2)

    @property
    def defense(self) -> int:
        """Total defense with armor bonus"""
        armor_bonus = self.armor.effect if self.armor else 0
        return self.base_defense + armor_bonus + (self.level)

    def gain_exp(self, amount: int, display: TextDisplay) -> bool:
        """Gain experience and check for level up"""
        self.exp += amount
        display.print_fast(f"Gained {amount} EXP!")

        leveled_up = False
        while self.exp >= self.exp_to_next:
            self.level_up(display)
            leveled_up = True

        return leveled_up

    def level_up(self, display: TextDisplay):
        """Level up the player"""
        self.exp -= self.exp_to_next
        self.level += 1
        self.exp_to_next = int(self.exp_to_next * 1.5)

        # Stat increases
        hp_gain = random.randint(8, 12)
        mana_gain = random.randint(3, 5)
        self.max_hp += hp_gain
        self.max_mana += mana_gain
        self.hp = self.max_hp
        self.mana = self.max_mana
        self.base_attack += random.randint(2, 4)
        self.base_defense += random.randint(1, 2)

        display.clear_screen()
        display.print_header("LEVEL UP!")
        display.type_text(f"You have reached level {self.level}!")
        display.type_text(f"HP +{hp_gain} (Max HP: {self.max_hp})")
        display.type_text(f"Mana +{mana_gain} (Max Mana: {self.max_mana})")
        display.type_text(f"Attack: {self.attack}, Defense: {self.defense}")

        # Check for new skills
        new_skills = [s for s in self.skills if s.level_required == self.level]
        if new_skills:
            display.print_separator()
            display.type_text("NEW SKILLS UNLOCKED:")
            for skill in new_skills:
                self.unlocked_skills.append(skill)
                display.type_text(f"  ⚡ {skill.name} - {skill.description}")

        display.pause()

    def heal(self, amount: int):
        """Heal the player"""
        self.hp = min(self.hp + amount, self.max_hp)

    def restore_mana(self, amount: int):
        """Restore mana"""
        self.mana = min(self.mana + amount, self.max_mana)

    def take_damage(self, damage: int) -> int:
        """Take damage, returns actual damage taken"""
        actual_damage = max(1, damage - self.defense)
        self.hp -= actual_damage
        return actual_damage

    def is_alive(self) -> bool:
        """Check if player is alive"""
        return self.hp > 0

    def add_item(self, item: Item):
        """Add item to inventory"""
        self.inventory.append(item)

    def remove_item(self, item: Item):
        """Remove item from inventory"""
        if item in self.inventory:
            self.inventory.remove(item)

    def equip_weapon(self, weapon: Item) -> bool:
        """Equip a weapon"""
        if weapon.item_type != "weapon":
            return False
        if weapon.level_required > self.level:
            return False

        if self.weapon:
            self.inventory.append(self.weapon)
        self.weapon = weapon
        if weapon in self.inventory:
            self.inventory.remove(weapon)
        return True

    def equip_armor(self, armor: Item) -> bool:
        """Equip armor"""
        if armor.item_type != "armor":
            return False
        if armor.level_required > self.level:
            return False

        if self.armor:
            self.inventory.append(self.armor)
        self.armor = armor
        if armor in self.inventory:
            self.inventory.remove(armor)
        return True

    def get_status(self) -> str:
        """Get player status string"""
        status = f"""
╔══════════════════════════════════════════════════════════╗
║  {self.name} - Level {self.level}
╠══════════════════════════════════════════════════════════╣
║  HP: {self.hp}/{self.max_hp}  |  Mana: {self.mana}/{self.max_mana}  |  Gold: {self.gold}g
║  EXP: {self.exp}/{self.exp_to_next}
║  Attack: {self.attack}  |  Defense: {self.defense}
║  Weapon: {self.weapon.name if self.weapon else 'None'}
║  Armor: {self.armor.name if self.armor else 'None'}
╚══════════════════════════════════════════════════════════╝
"""
        return status

    def to_dict(self) -> Dict:
        """Convert player to dictionary for saving"""
        return {
            'name': self.name,
            'level': self.level,
            'exp': self.exp,
            'exp_to_next': self.exp_to_next,
            'max_hp': self.max_hp,
            'hp': self.hp,
            'max_mana': self.max_mana,
            'mana': self.mana,
            'base_attack': self.base_attack,
            'base_defense': self.base_defense,
            'weapon': self.weapon.to_dict() if self.weapon else None,
            'armor': self.armor.to_dict() if self.armor else None,
            'inventory': [item.to_dict() for item in self.inventory],
            'gold': self.gold,
            'skills': [skill.to_dict() for skill in self.skills],
            'unlocked_skills': [skill.to_dict() for skill in self.unlocked_skills],
            'cleared_towns': self.cleared_towns,
            'active_quests': self.active_quests,
            'completed_quests': self.completed_quests
        }

    @staticmethod
    def from_dict(data: Dict) -> 'Player':
        """Create player from dictionary"""
        player = Player(data['name'])
        player.level = data['level']
        player.exp = data['exp']
        player.exp_to_next = data['exp_to_next']
        player.max_hp = data['max_hp']
        player.hp = data['hp']
        player.max_mana = data['max_mana']
        player.mana = data['mana']
        player.base_attack = data['base_attack']
        player.base_defense = data['base_defense']
        player.weapon = Item.from_dict(data['weapon']) if data['weapon'] else None
        player.armor = Item.from_dict(data['armor']) if data['armor'] else None
        player.inventory = [Item.from_dict(item) for item in data['inventory']]
        player.gold = data['gold']
        player.skills = [Skill.from_dict(skill) for skill in data['skills']]
        player.unlocked_skills = [Skill.from_dict(skill) for skill in data['unlocked_skills']]
        player.cleared_towns = data['cleared_towns']
        player.active_quests = data['active_quests']
        player.completed_quests = data['completed_quests']
        return player


# =============================================================================
# ENEMY SYSTEM
# =============================================================================

class Enemy:
    """Represents an enemy"""

    def __init__(self, name: str, level: int, hp: int, attack: int,
                 defense: int, exp_reward: int, gold_reward: int,
                 description: str = ""):
        self.name = name
        self.level = level
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.exp_reward = exp_reward
        self.gold_reward = gold_reward
        self.description = description

    def take_damage(self, damage: int) -> int:
        """Take damage, returns actual damage taken"""
        actual_damage = max(1, damage - self.defense)
        self.hp -= actual_damage
        return actual_damage

    def is_alive(self) -> bool:
        """Check if enemy is alive"""
        return self.hp > 0

    def get_action(self) -> str:
        """Get enemy action (simple AI)"""
        return random.choice(["attack", "attack", "defend"])


# =============================================================================
# COMBAT SYSTEM
# =============================================================================

class Combat:
    """Handles combat encounters"""

    def __init__(self, player: Player, enemy: Enemy, display: TextDisplay):
        self.player = player
        self.enemy = enemy
        self.display = display
        self.turn = 0

    def start(self) -> bool:
        """Start combat, returns True if player wins"""
        self.display.clear_screen()
        self.display.print_header("COMBAT")
        self.display.type_text(f"A {self.enemy.name} (Lv{self.enemy.level}) appears!")
        if self.enemy.description:
            self.display.type_text(self.enemy.description)
        time.sleep(0.5)

        while self.player.is_alive() and self.enemy.is_alive():
            self.turn += 1
            self.display_combat_status()

            # Player turn
            action = self.get_player_action()
            if action == "run":
                if self.attempt_run():
                    return False
                else:
                    self.display.type_text("Failed to escape!")
            elif action == "attack":
                self.player_attack()
            elif action.startswith("skill_"):
                skill_index = int(action.split("_")[1])
                self.use_skill(skill_index)
            elif action == "item":
                if not self.use_item():
                    continue  # Don't use turn if no item used

            if not self.enemy.is_alive():
                break

            # Enemy turn
            time.sleep(0.5)
            self.enemy_turn()

            if not self.player.is_alive():
                break

            time.sleep(0.5)

        return self.handle_combat_end()

    def display_combat_status(self):
        """Display current combat status"""
        self.display.print_separator()
        print(f"Player HP: {self.player.hp}/{self.player.max_hp} | Mana: {self.player.mana}/{self.player.max_mana}")
        print(f"Enemy HP: {self.enemy.hp}/{self.enemy.max_hp}")
        self.display.print_separator()

    def get_player_action(self) -> str:
        """Get player's combat action"""
        print("\nWhat will you do?")
        print("1. Attack")
        print("2. Skills")
        print("3. Items")
        print("4. Run")

        choice = input("\nChoice: ").strip()

        if choice == "1":
            return "attack"
        elif choice == "2":
            return self.choose_skill()
        elif choice == "3":
            return "item"
        elif choice == "4":
            return "run"
        else:
            self.display.print_fast("Invalid choice!")
            return self.get_player_action()

    def choose_skill(self) -> str:
        """Let player choose a skill"""
        usable_skills = [s for s in self.player.unlocked_skills if s.can_use(self.player)]

        if not usable_skills:
            self.display.print_fast("No skills available!")
            time.sleep(0.5)
            return self.get_player_action()

        print("\nAvailable Skills:")
        for i, skill in enumerate(usable_skills):
            print(f"{i+1}. {skill}")
        print("0. Back")

        choice = input("\nChoice: ").strip()

        if choice == "0":
            return self.get_player_action()

        try:
            skill_index = int(choice) - 1
            if 0 <= skill_index < len(usable_skills):
                return f"skill_{skill_index}"
            else:
                self.display.print_fast("Invalid choice!")
                return self.choose_skill()
        except ValueError:
            self.display.print_fast("Invalid choice!")
            return self.choose_skill()

    def player_attack(self):
        """Player performs basic attack"""
        damage = random.randint(self.player.attack - 2, self.player.attack + 2)
        actual_damage = self.enemy.take_damage(damage)

        self.display.type_text(f"You attack the {self.enemy.name}!")
        self.display.type_text(f"Dealt {actual_damage} damage!")

    def use_skill(self, skill_index: int):
        """Player uses a skill"""
        usable_skills = [s for s in self.player.unlocked_skills if s.can_use(self.player)]
        skill = usable_skills[skill_index]

        self.player.mana -= skill.mana_cost

        if skill.skill_type == "attack":
            damage = skill.damage + random.randint(-2, 2)
            actual_damage = self.enemy.take_damage(damage)
            self.display.type_text(f"You use {skill.name}!")
            self.display.type_text(f"Dealt {actual_damage} damage!")
        elif skill.skill_type == "heal":
            self.player.heal(skill.damage)
            self.display.type_text(f"You use {skill.name}!")
            self.display.type_text(f"Restored {skill.damage} HP!")

    def use_item(self) -> bool:
        """Player uses an item, returns True if item was used"""
        consumables = [item for item in self.player.inventory if item.item_type == "consumable"]

        if not consumables:
            self.display.print_fast("No items to use!")
            time.sleep(0.5)
            return False

        print("\nItems:")
        for i, item in enumerate(consumables):
            print(f"{i+1}. {item.name} - {item.description}")
        print("0. Back")

        choice = input("\nChoice: ").strip()

        if choice == "0":
            return False

        try:
            item_index = int(choice) - 1
            if 0 <= item_index < len(consumables):
                item = consumables[item_index]
                self.player.heal(item.effect)
                self.player.remove_item(item)
                self.display.type_text(f"Used {item.name}! Restored {item.effect} HP!")
                return True
            else:
                self.display.print_fast("Invalid choice!")
                return self.use_item()
        except ValueError:
            self.display.print_fast("Invalid choice!")
            return self.use_item()

    def enemy_turn(self):
        """Enemy takes their turn"""
        action = self.enemy.get_action()

        if action == "attack":
            damage = random.randint(self.enemy.attack - 2, self.enemy.attack + 2)
            actual_damage = self.player.take_damage(damage)
            self.display.type_text(f"The {self.enemy.name} attacks!")
            self.display.type_text(f"You take {actual_damage} damage!")
        elif action == "defend":
            self.display.type_text(f"The {self.enemy.name} takes a defensive stance!")

    def attempt_run(self) -> bool:
        """Attempt to run from combat"""
        chance = random.random()
        return chance > 0.5

    def handle_combat_end(self) -> bool:
        """Handle end of combat"""
        time.sleep(0.5)
        self.display.print_separator()

        if self.player.is_alive():
            self.display.type_text(f"Victory! The {self.enemy.name} has been defeated!")
            self.player.gain_exp(self.enemy.exp_reward, self.display)
            self.player.gold += self.enemy.gold_reward
            self.display.print_fast(f"Gained {self.enemy.gold_reward} gold!")

            # Random item drop
            if random.random() < 0.3:
                dropped_item = self.generate_random_item()
                self.display.type_text(f"Found {dropped_item.name}!")
                self.player.add_item(dropped_item)

            self.display.pause()
            return True
        else:
            self.display.type_text("You have been defeated...")
            return False

    def generate_random_item(self) -> Item:
        """Generate a random item drop"""
        item_type = random.choice(["consumable", "consumable", "weapon", "armor"])

        if item_type == "consumable":
            return Item("Health Potion", "Restores 30 HP", "consumable", 15, 30)
        elif item_type == "weapon":
            weapons = [
                Item("Iron Sword", "A basic iron sword", "weapon", 50, 5, 0),
                Item("Steel Blade", "A sharp steel blade", "weapon", 100, 10, 3),
            ]
            return random.choice(weapons)
        else:
            armors = [
                Item("Leather Armor", "Basic leather protection", "armor", 40, 3, 0),
                Item("Iron Armor", "Sturdy iron plates", "armor", 80, 6, 3),
            ]
            return random.choice(armors)


# =============================================================================
# LOCATION SYSTEM
# =============================================================================

class Location:
    """Represents a town or dungeon"""

    def __init__(self, name: str, description: str, is_plagued: bool = False,
                 level_requirement: int = 0):
        self.name = name
        self.description = description
        self.is_plagued = is_plagued
        self.level_requirement = level_requirement
        self.cleared = False
        self.npcs: List[Dict] = []
        self.shop_items: List[Item] = []

    def add_npc(self, name: str, dialogue: List[str], quest: Optional[Dict] = None):
        """Add an NPC to this location"""
        self.npcs.append({
            "name": name,
            "dialogue": dialogue,
            "quest": quest
        })

    def add_shop_item(self, item: Item):
        """Add item to shop"""
        self.shop_items.append(item)

    def to_dict(self) -> Dict:
        """Convert location to dictionary for saving"""
        return {
            'name': self.name,
            'cleared': self.cleared
        }


# =============================================================================
# GAME CONTENT - Skills, Items, Enemies, Locations
# =============================================================================

def initialize_skills() -> List[Skill]:
    """Initialize all available skills"""
    return [
        Skill("Divine Strike", "Channel divine power for extra damage", 15, 5, 1, "attack"),
        Skill("Healing Light", "Restore HP with holy energy", 25, 8, 2, "heal"),
        Skill("Smite", "Unleash devastating divine wrath", 25, 10, 4, "attack"),
        Skill("Sacred Barrier", "Reduce incoming damage", 0, 12, 5, "buff"),
        Skill("Judgment", "Ultimate divine attack", 40, 20, 7, "attack"),
        Skill("Renewal", "Fully restore HP", 50, 15, 8, "heal"),
        Skill("Godly Fury", "Massive damage to all foes", 60, 25, 10, "attack"),
    ]


def create_game_items() -> Dict[str, Item]:
    """Create all game items"""
    return {
        # Consumables
        "health_potion": Item("Health Potion", "Restores 30 HP", "consumable", 15, 30),
        "greater_potion": Item("Greater Health Potion", "Restores 60 HP", "consumable", 30, 60),
        "mana_potion": Item("Mana Potion", "Restores 20 Mana", "consumable", 20, 20),

        # Weapons
        "broken_sword": Item("Broken Sword", "A fragment of your divine weapon", "weapon", 10, 3, 0),
        "iron_sword": Item("Iron Sword", "A basic iron sword", "weapon", 50, 8, 0),
        "steel_blade": Item("Steel Blade", "A sharp steel blade", "weapon", 120, 15, 3),
        "blessed_sword": Item("Blessed Sword", "Infused with holy power", "weapon", 250, 25, 5),
        "divine_blade": Item("Divine Blade", "A weapon worthy of a god", "weapon", 500, 40, 8),

        # Armor
        "tattered_robe": Item("Tattered Robe", "Remnants of divine garments", "armor", 10, 2, 0),
        "leather_armor": Item("Leather Armor", "Basic leather protection", "armor", 40, 5, 0),
        "iron_armor": Item("Iron Armor", "Sturdy iron plates", "armor", 100, 10, 3),
        "blessed_armor": Item("Blessed Armor", "Protected by divine magic", "armor", 220, 18, 5),
        "divine_armor": Item("Divine Armor", "Armor of the gods", "armor", 480, 30, 8),
    }


def create_enemy(enemy_type: str, level_modifier: int = 0) -> Enemy:
    """Create an enemy based on type"""
    enemies = {
        "plagued_rat": {
            "name": "Plagued Rat",
            "level": 0,
            "hp": 20,
            "attack": 3,
            "defense": 1,
            "exp": 15,
            "gold": 5,
            "desc": "A rat corrupted by the plague, its eyes glowing with sickness."
        },
        "infected_villager": {
            "name": "Infected Villager",
            "level": 1,
            "hp": 35,
            "attack": 6,
            "defense": 2,
            "exp": 25,
            "gold": 10,
            "desc": "Once human, now a hollow shell driven by the plague."
        },
        "plague_beast": {
            "name": "Plague Beast",
            "level": 3,
            "hp": 60,
            "attack": 12,
            "defense": 5,
            "exp": 50,
            "gold": 25,
            "desc": "A monstrous creature born from concentrated plague."
        },
        "corrupted_knight": {
            "name": "Corrupted Knight",
            "level": 5,
            "hp": 100,
            "attack": 18,
            "defense": 10,
            "exp": 80,
            "gold": 40,
            "desc": "A once-noble warrior, now a puppet of darkness."
        },
        "plague_lord": {
            "name": "Plague Lord",
            "level": 7,
            "hp": 150,
            "attack": 25,
            "defense": 15,
            "exp": 150,
            "gold": 75,
            "desc": "A powerful demon that commands the plague's spread."
        },
        "harbinger": {
            "name": "Harbinger of Decay",
            "level": 10,
            "hp": 250,
            "attack": 35,
            "defense": 20,
            "exp": 300,
            "gold": 150,
            "desc": "The source of all plague. Defeat it to save the world."
        },
    }

    if enemy_type not in enemies:
        enemy_type = "plagued_rat"

    template = enemies[enemy_type]
    level = template["level"] + level_modifier

    return Enemy(
        name=template["name"],
        level=level,
        hp=template["hp"] + (level_modifier * 10),
        attack=template["attack"] + (level_modifier * 2),
        defense=template["defense"] + level_modifier,
        exp_reward=template["exp"] + (level_modifier * 5),
        gold_reward=template["gold"] + (level_modifier * 3),
        description=template["desc"]
    )


def create_locations() -> List[Location]:
    """Create all game locations"""
    locations = []

    # Starting area - The Shrine of Awakening
    shrine = Location("Shrine of Awakening",
                      "The place where you first awakened. Ancient and sacred.",
                      is_plagued=False, level_requirement=0)
    shrine.add_npc("Elder Spirit",
                   ["Welcome back, Forgotten One...",
                    "You have been dead for a thousand years.",
                    "The world has fallen to a terrible plague in your absence.",
                    "You must reclaim your power and cleanse the land."],
                   quest=None)
    locations.append(shrine)

    # Town 1 - Millbrook (Plagued)
    millbrook = Location("Millbrook",
                        "A small farming village, now overrun by plague.",
                        is_plagued=True, level_requirement=0)
    locations.append(millbrook)

    # Town 2 - Riverside (Plagued)
    riverside = Location("Riverside",
                        "A merchant town by the river, consumed by darkness.",
                        is_plagued=True, level_requirement=3)
    locations.append(riverside)

    # Town 3 - Ironforge (Plagued)
    ironforge = Location("Ironforge",
                        "A fortress city of blacksmiths, now fallen.",
                        is_plagued=True, level_requirement=5)
    locations.append(ironforge)

    # Town 4 - Sanctum (Plagued)
    sanctum = Location("Sanctum",
                      "The holy capital, corrupted at its core.",
                      is_plagued=True, level_requirement=8)
    locations.append(sanctum)

    # Final Area - Heart of Plague
    heart = Location("Heart of Plague",
                    "The source of all corruption. The final battle awaits.",
                    is_plagued=True, level_requirement=10)
    locations.append(heart)

    return locations


# =============================================================================
# MAIN GAME CLASS
# =============================================================================

class Game:
    """Main game controller"""

    SAVE_DIR = Path.home() / ".plague_god_saves"

    def __init__(self):
        self.display = TextDisplay()
        self.player: Optional[Player] = None
        self.locations: List[Location] = []
        self.current_location: Optional[Location] = None
        self.game_items = create_game_items()
        self.running = True
        self.save_file: Optional[Path] = None

        # Ensure save directory exists
        self.SAVE_DIR.mkdir(exist_ok=True)

    def start(self):
        """Start the game"""
        # Show loading screen
        self.display.show_loading_screen()

        # Show main menu
        self.main_menu()

    def main_menu(self):
        """Display main menu"""
        while True:
            self.display.clear_screen()
            self.display.print_header("PLAGUE GOD - MAIN MENU")

            print("1. New Game")
            print("2. Load Game")
            print("3. Quit")

            choice = input("\nChoice: ").strip()

            if choice == "1":
                self.new_game()
                break
            elif choice == "2":
                if self.load_game_menu():
                    self.main_game_loop()
                    break
            elif choice == "3":
                self.display.type_text("\nThanks for playing!")
                sys.exit(0)
            else:
                self.display.print_fast("Invalid choice!")
                time.sleep(0.5)

    def new_game(self):
        """Start a new game"""
        self.display.clear_screen()
        self.show_intro()
        self.create_character()
        self.setup_game()
        self.main_game_loop()

    def save_game(self) -> bool:
        """Save the current game state"""
        try:
            # Generate save file name based on character name and timestamp
            if not self.save_file:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                safe_name = "".join(c if c.isalnum() else "_" for c in self.player.name)
                filename = f"{safe_name}_{timestamp}.sav"
                self.save_file = self.SAVE_DIR / filename

            save_data = {
                'version': '1.0',
                'timestamp': datetime.now().isoformat(),
                'player': self.player.to_dict(),
                'current_location': self.current_location.name,
                'locations': [loc.to_dict() for loc in self.locations]
            }

            with open(self.save_file, 'w') as f:
                json.dump(save_data, f, indent=2)

            self.display.print_fast(f"Game saved successfully!")
            return True

        except Exception as e:
            self.display.print_fast(f"Failed to save game: {e}")
            return False

    def load_game_menu(self) -> bool:
        """Display load game menu and load selected save"""
        self.display.clear_screen()
        self.display.print_header("LOAD GAME")

        # Get all save files
        save_files = sorted(list(self.SAVE_DIR.glob("*.sav")), key=lambda x: x.stat().st_mtime, reverse=True)

        if not save_files:
            self.display.print_fast("No save files found!")
            self.display.pause()
            return False

        print("Available Saves:\n")
        for i, save_file in enumerate(save_files):
            try:
                with open(save_file, 'r') as f:
                    data = json.load(f)
                    player_data = data['player']
                    timestamp = datetime.fromisoformat(data['timestamp'])

                    print(f"{i+1}. {player_data['name']} - Level {player_data['level']}")
                    print(f"   Location: {data['current_location']}")
                    print(f"   Saved: {timestamp.strftime('%Y-%m-%d %H:%M')}")
                    print()
            except Exception as e:
                print(f"{i+1}. [Corrupted Save File]")
                print()

        print("0. Back to Main Menu")

        choice = input("\nLoad save (enter number): ").strip()

        if choice == "0":
            return False

        try:
            save_index = int(choice) - 1
            if 0 <= save_index < len(save_files):
                return self.load_game(save_files[save_index])
            else:
                self.display.print_fast("Invalid choice!")
                time.sleep(0.5)
                return False
        except ValueError:
            self.display.print_fast("Invalid choice!")
            time.sleep(0.5)
            return False

    def load_game(self, save_file: Path) -> bool:
        """Load game from save file"""
        try:
            with open(save_file, 'r') as f:
                data = json.load(f)

            # Restore player
            self.player = Player.from_dict(data['player'])

            # Setup game world
            self.setup_game()

            # Restore location states
            location_data = {loc['name']: loc for loc in data['locations']}
            for loc in self.locations:
                if loc.name in location_data:
                    loc.cleared = location_data[loc.name]['cleared']

            # Set current location
            current_loc_name = data['current_location']
            for loc in self.locations:
                if loc.name == current_loc_name:
                    self.current_location = loc
                    break

            self.save_file = save_file

            self.display.clear_screen()
            self.display.type_text("Game loaded successfully!")
            self.display.type_text(f"Welcome back, {self.player.name}!")
            self.display.pause()

            return True

        except Exception as e:
            self.display.print_fast(f"Failed to load game: {e}")
            self.display.pause()
            return False

    def show_intro(self):
        """Show game introduction"""
        self.display.print_header("PLAGUE GOD")
        self.display.type_text("In the beginning, you were divine...")
        time.sleep(1)
        self.display.type_text("A god of healing, protector of the mortal realm.")
        time.sleep(1)
        self.display.type_text("But you fell in battle against an ancient evil.")
        time.sleep(1)
        self.display.type_text("For a thousand years, you lay dormant, forgotten.")
        time.sleep(1.5)
        self.display.print_separator()
        self.display.type_text("Now, you awaken to a world consumed by plague.")
        time.sleep(1)
        self.display.type_text("Your power has faded. You must start from nothing.")
        time.sleep(1)
        self.display.type_text("Reclaim your divine strength. Save the world once more.")
        time.sleep(1.5)
        self.display.pause()

    def create_character(self):
        """Create player character"""
        self.display.clear_screen()
        self.display.print_header("CHARACTER CREATION")

        name = input("What is your name? (Press Enter for 'Forgotten God'): ").strip()
        if not name:
            name = "Forgotten God"

        self.player = Player(name)
        self.player.skills = initialize_skills()

        # Give starting equipment
        self.player.equip_weapon(self.game_items["broken_sword"])
        self.player.equip_armor(self.game_items["tattered_robe"])
        self.player.add_item(self.game_items["health_potion"])
        self.player.add_item(self.game_items["health_potion"])

        self.display.type_text(f"\nWelcome, {self.player.name}.")
        self.display.type_text("Your journey begins at level 0.")
        self.display.pause()

    def setup_game(self):
        """Setup game world"""
        self.locations = create_locations()
        self.current_location = self.locations[0]  # Start at shrine

        # Setup shops in cleared towns
        self.setup_shops()

    def setup_shops(self):
        """Setup shop inventories"""
        # Shrine shop (appears after first town cleared)
        shrine = self.locations[0]
        shrine.add_shop_item(self.game_items["health_potion"])
        shrine.add_shop_item(self.game_items["mana_potion"])
        shrine.add_shop_item(self.game_items["iron_sword"])
        shrine.add_shop_item(self.game_items["leather_armor"])

    def main_game_loop(self):
        """Main game loop"""
        while self.running and self.player.is_alive():
            self.display.clear_screen()
            self.show_location()
            choice = self.get_location_action()

            if choice == "explore":
                self.explore_dungeon()
            elif choice == "talk":
                self.talk_to_npcs()
            elif choice == "shop":
                self.visit_shop()
            elif choice == "status":
                self.show_status()
            elif choice == "inventory":
                self.manage_inventory()
            elif choice == "travel":
                self.travel()
            elif choice == "rest":
                self.rest()
            elif choice == "save":
                self.save_game()
                self.display.pause()
            elif choice == "quit":
                self.quit_game()

        if not self.player.is_alive():
            self.game_over()

    def show_location(self):
        """Show current location"""
        self.display.print_header(self.current_location.name)
        print(self.current_location.description)

        if self.current_location.cleared:
            print("\n[This area has been cleansed of the plague]")
        elif self.current_location.is_plagued:
            print("\n[WARNING: This area is infected with plague]")

        print(f"\nYour Level: {self.player.level}")
        self.display.print_separator()

    def get_location_action(self) -> str:
        """Get player action at location"""
        print("\nWhat will you do?")

        actions = []
        if self.current_location.is_plagued and not self.current_location.cleared:
            print("1. Explore the dungeon")
            actions.append("explore")

        if self.current_location.npcs:
            print(f"{len(actions)+1}. Talk to NPCs")
            actions.append("talk")

        if self.current_location.cleared or not self.current_location.is_plagued:
            print(f"{len(actions)+1}. Visit Shop")
            actions.append("shop")

        print(f"{len(actions)+1}. Check Status")
        actions.append("status")

        print(f"{len(actions)+1}. Manage Inventory")
        actions.append("inventory")

        print(f"{len(actions)+1}. Travel")
        actions.append("travel")

        print(f"{len(actions)+1}. Rest")
        actions.append("rest")

        print(f"{len(actions)+1}. Save Game")
        actions.append("save")

        print(f"{len(actions)+1}. Quit Game")
        actions.append("quit")

        choice = input("\nChoice: ").strip()

        try:
            index = int(choice) - 1
            if 0 <= index < len(actions):
                return actions[index]
            else:
                self.display.print_fast("Invalid choice!")
                time.sleep(0.5)
                return self.get_location_action()
        except ValueError:
            self.display.print_fast("Invalid choice!")
            time.sleep(0.5)
            return self.get_location_action()

    def explore_dungeon(self):
        """Explore a plagued area (dungeon crawling)"""
        self.display.clear_screen()
        self.display.print_header(f"EXPLORING {self.current_location.name}")

        # Random encounters
        num_encounters = random.randint(3, 5)
        encounters_won = 0

        for i in range(num_encounters):
            self.display.type_text(f"\nEncounter {i+1}/{num_encounters}")
            time.sleep(0.5)

            # Generate appropriate enemy
            enemy = self.generate_dungeon_enemy()

            combat = Combat(self.player, enemy, self.display)
            if combat.start():
                encounters_won += 1
            else:
                self.display.type_text("You flee from the dungeon!")
                self.display.pause()
                return

            if not self.player.is_alive():
                return

        # Boss fight
        if encounters_won == num_encounters:
            self.display.type_text("\nYou reach the heart of the corruption...")
            time.sleep(1)
            boss = self.generate_boss()

            combat = Combat(self.player, boss, self.display)
            if combat.start():
                self.clear_dungeon()
            else:
                self.display.type_text("You flee from the boss!")
                self.display.pause()

    def generate_dungeon_enemy(self) -> Enemy:
        """Generate enemy appropriate for current dungeon"""
        location_index = self.locations.index(self.current_location)

        if location_index <= 1:
            enemy_types = ["plagued_rat", "infected_villager"]
        elif location_index <= 2:
            enemy_types = ["infected_villager", "plague_beast"]
        elif location_index <= 3:
            enemy_types = ["plague_beast", "corrupted_knight"]
        else:
            enemy_types = ["corrupted_knight", "plague_lord"]

        enemy_type = random.choice(enemy_types)
        return create_enemy(enemy_type, random.randint(0, 2))

    def generate_boss(self) -> Enemy:
        """Generate boss for current dungeon"""
        location_index = self.locations.index(self.current_location)

        if location_index <= 1:
            return create_enemy("plague_beast", 1)
        elif location_index <= 2:
            return create_enemy("corrupted_knight", 1)
        elif location_index <= 3:
            return create_enemy("plague_lord", 1)
        elif location_index <= 4:
            return create_enemy("plague_lord", 2)
        else:
            return create_enemy("harbinger", 0)

    def clear_dungeon(self):
        """Clear the current dungeon"""
        self.current_location.cleared = True
        self.player.cleared_towns.append(self.current_location.name)

        self.display.clear_screen()
        self.display.print_header("DUNGEON CLEARED!")
        self.display.type_text(f"The plague has been lifted from {self.current_location.name}!")
        self.display.type_text("The people are saved. Your divine power grows stronger.")

        # Bonus rewards
        bonus_exp = 100 * (self.locations.index(self.current_location) + 1)
        bonus_gold = 50 * (self.locations.index(self.current_location) + 1)

        self.player.gain_exp(bonus_exp, self.display)
        self.player.gold += bonus_gold
        self.display.print_fast(f"Gained {bonus_gold} gold!")

        # Check for game completion
        if self.current_location.name == "Heart of Plague":
            self.game_won()
            return

        self.display.pause()

    def talk_to_npcs(self):
        """Talk to NPCs at location"""
        self.display.clear_screen()
        self.display.print_header("NPCs")

        if not self.current_location.npcs:
            self.display.print_fast("No one here to talk to.")
            self.display.pause()
            return

        for npc in self.current_location.npcs:
            print(f"\n{npc['name']}:")
            for line in npc['dialogue']:
                self.display.type_text(f"  \"{line}\"")
                time.sleep(0.5)

        self.display.pause()

    def visit_shop(self):
        """Visit the shop"""
        self.display.clear_screen()
        self.display.print_header("SHOP")

        print(f"Your Gold: {self.player.gold}g\n")

        if not self.current_location.shop_items:
            # Add default shop items
            self.current_location.shop_items = [
                self.game_items["health_potion"],
                self.game_items["greater_potion"],
                self.game_items["mana_potion"],
            ]

            # Add better items based on progress
            if len(self.player.cleared_towns) >= 1:
                self.current_location.shop_items.append(self.game_items["steel_blade"])
                self.current_location.shop_items.append(self.game_items["iron_armor"])
            if len(self.player.cleared_towns) >= 2:
                self.current_location.shop_items.append(self.game_items["blessed_sword"])
                self.current_location.shop_items.append(self.game_items["blessed_armor"])

        while True:
            print("\nAvailable Items:")
            for i, item in enumerate(self.current_location.shop_items):
                print(f"{i+1}. {item}")
            print("0. Leave")

            choice = input("\nBuy item (enter number): ").strip()

            if choice == "0":
                break

            try:
                item_index = int(choice) - 1
                if 0 <= item_index < len(self.current_location.shop_items):
                    item = self.current_location.shop_items[item_index]
                    if self.player.gold >= item.value:
                        self.player.gold -= item.value
                        self.player.add_item(item)
                        self.display.print_fast(f"Purchased {item.name}!")
                        time.sleep(0.5)
                    else:
                        self.display.print_fast("Not enough gold!")
                        time.sleep(0.5)
                else:
                    self.display.print_fast("Invalid choice!")
            except ValueError:
                self.display.print_fast("Invalid choice!")

    def show_status(self):
        """Show player status"""
        self.display.clear_screen()
        print(self.player.get_status())

        print("\nUnlocked Skills:")
        if self.player.unlocked_skills:
            for skill in self.player.unlocked_skills:
                print(f"  - {skill}")
        else:
            print("  None yet")

        print(f"\nTowns Cleansed: {len(self.player.cleared_towns)}")
        for town in self.player.cleared_towns:
            print(f"  ✓ {town}")

        self.display.pause()

    def manage_inventory(self):
        """Manage inventory"""
        self.display.clear_screen()
        self.display.print_header("INVENTORY")

        while True:
            print(f"\nGold: {self.player.gold}g")
            print(f"Equipped Weapon: {self.player.weapon.name if self.player.weapon else 'None'}")
            print(f"Equipped Armor: {self.player.armor.name if self.player.armor else 'None'}")
            print("\nInventory:")

            if not self.player.inventory:
                print("  Empty")
            else:
                for i, item in enumerate(self.player.inventory):
                    print(f"{i+1}. {item}")

            print("\n0. Back")
            choice = input("\nEquip/Use item (enter number): ").strip()

            if choice == "0":
                break

            try:
                item_index = int(choice) - 1
                if 0 <= item_index < len(self.player.inventory):
                    item = self.player.inventory[item_index]

                    if item.item_type == "weapon":
                        if self.player.equip_weapon(item):
                            self.display.print_fast(f"Equipped {item.name}!")
                        else:
                            self.display.print_fast(f"Cannot equip (Level {item.level_required} required)")
                    elif item.item_type == "armor":
                        if self.player.equip_armor(item):
                            self.display.print_fast(f"Equipped {item.name}!")
                        else:
                            self.display.print_fast(f"Cannot equip (Level {item.level_required} required)")
                    elif item.item_type == "consumable":
                        self.player.heal(item.effect)
                        self.player.remove_item(item)
                        self.display.print_fast(f"Used {item.name}!")

                    time.sleep(0.5)
                else:
                    self.display.print_fast("Invalid choice!")
            except ValueError:
                self.display.print_fast("Invalid choice!")

    def travel(self):
        """Travel to different location"""
        self.display.clear_screen()
        self.display.print_header("TRAVEL")

        print("Available Locations:")
        available_locations = []

        for i, location in enumerate(self.locations):
            status = ""
            if location.cleared:
                status = " [CLEARED]"
            elif location.is_plagued:
                status = " [PLAGUED]"

            if location.level_requirement <= self.player.level:
                print(f"{len(available_locations)+1}. {location.name}{status} (Lv{location.level_requirement})")
                available_locations.append(location)
            else:
                print(f"   {location.name} [LOCKED - Level {location.level_requirement} required]")

        print("0. Cancel")

        choice = input("\nTravel to: ").strip()

        if choice == "0":
            return

        try:
            loc_index = int(choice) - 1
            if 0 <= loc_index < len(available_locations):
                self.current_location = available_locations[loc_index]
                self.display.print_fast(f"Traveling to {self.current_location.name}...")
                time.sleep(1)
            else:
                self.display.print_fast("Invalid choice!")
                time.sleep(0.5)
        except ValueError:
            self.display.print_fast("Invalid choice!")
            time.sleep(0.5)

    def rest(self):
        """Rest to restore HP and Mana"""
        self.display.clear_screen()
        self.display.print_header("REST")

        if self.current_location.is_plagued and not self.current_location.cleared:
            self.display.type_text("You cannot rest in a plagued area!")
            self.display.pause()
            return

        self.display.type_text("You rest and recover your strength...")
        time.sleep(1)

        self.player.hp = self.player.max_hp
        self.player.mana = self.player.max_mana

        self.display.type_text("HP and Mana fully restored!")
        self.display.pause()

    def quit_game(self):
        """Quit the game"""
        confirm = input("\nAre you sure you want to quit? (yes/no): ").strip().lower()
        if confirm in ["yes", "y"]:
            self.running = False
            self.display.type_text("\nThanks for playing!")

    def game_over(self):
        """Handle game over"""
        self.display.clear_screen()
        self.display.print_header("GAME OVER")
        self.display.type_text("You have fallen...")
        self.display.type_text("The plague continues to spread unchecked.")
        self.display.type_text("The world needed you, but you were not strong enough.")
        time.sleep(2)
        self.display.type_text("\nBut a god cannot truly die...")
        self.display.type_text("Perhaps you will awaken again, in another time.")
        self.display.pause()
        self.running = False

    def game_won(self):
        """Handle game victory"""
        self.display.clear_screen()
        self.display.print_header("VICTORY!")
        self.display.type_text("The Harbinger of Decay falls before your divine might!")
        time.sleep(1.5)
        self.display.type_text("The plague begins to dissipate, cleansed by your power.")
        time.sleep(1.5)
        self.display.type_text("Across the land, the infected are freed from corruption.")
        time.sleep(1.5)
        self.display.type_text("Towns rebuild. Life returns. Hope is restored.")
        time.sleep(2)
        self.display.print_separator()
        self.display.type_text(f"You have reclaimed your divine power, {self.player.name}.")
        time.sleep(1.5)
        self.display.type_text("The world is saved once more.")
        time.sleep(1.5)
        self.display.type_text("Your legend will be remembered for eternity.")
        time.sleep(2)
        self.display.print_separator()
        self.display.type_text(f"\nFinal Level: {self.player.level}")
        self.display.type_text(f"Towns Saved: {len(self.player.cleared_towns)}")
        self.display.pause()
        self.running = False


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

def main():
    """Main entry point"""
    game = Game()
    game.start()


if __name__ == "__main__":
    main()
