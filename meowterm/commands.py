#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏命令系统 - 处理所有用户输入命令
"""

import random
import time
from typing import Optional
from .models import Cat, GameState
from .cat_logic import (
    display_statistics, 
    calculate_interaction_effectiveness,
    validate_cat_index
)
from .config import PERSONALITIES, TERMINAL_WIDTH


class CommandHandler:
    """命令处理器 - 处理所有游戏命令"""
    
    def __init__(self):
        self.commands = {
            "feed": self.feed_all_cats,
            "play": self.play_with_all_cats,
            "sleep": self.let_cats_sleep,
            "pet": self.pet_all_cats,
            "add-cat": self.add_new_cat,
            "remove-cat": self.remove_cat,
            "show": self.show_cats,
            "stats": self.show_statistics,
            "help": self.show_help,
            "select": self.select_cat_interaction
        }
    
    def execute_command(self, state: GameState, command_input: str) -> str:
        """执行用户输入的命令"""
        cmd_parts = command_input.strip().lower().split()
        if not cmd_parts:
            return "No command entered."
        
        main_command = cmd_parts[0]
        
        if main_command in self.commands:
            if main_command == "select":
                return self._handle_select_command(state, cmd_parts)
            else:
                return self.commands[main_command](state)
        else:
            return "Unknown command! Type 'help' for available commands."
    
    def _handle_select_command(self, state: GameState, cmd_parts: list) -> str:
        """处理选择猫咪的命令"""
        if len(cmd_parts) != 3:
            return "Usage: select <cat_number> <action>"
        
        try:
            cat_index = int(cmd_parts[1])
            action = cmd_parts[2]
            return self.select_cat_interaction(state, cat_index, action)
        except (ValueError, IndexError):
            return "Usage: select <cat_number> <action>"
    
    def feed_all_cats(self, state: GameState) -> str:
        """喂食所有猫咪"""
        if not state.cats:
            return "No cats to feed!"
        
        fed_cats = []
        for cat in state.cats:
            effectiveness = calculate_interaction_effectiveness(cat, "feed")
            hunger_reduction = int(20 * effectiveness)
            happiness_boost = int(10 * effectiveness)
            
            cat.hunger = max(0, cat.hunger - hunger_reduction)
            cat.happiness = min(100, cat.happiness + happiness_boost)
            cat.gain_experience(3)
            
            fed_cats.append(f"{cat.name} (-{hunger_reduction} hunger)")
        
        return f"🍽️ Fed all cats! {', '.join(fed_cats)}"
    
    def play_with_all_cats(self, state: GameState) -> str:
        """与所有猫咪玩耍"""
        if not state.cats:
            return "No cats to play with!"
        
        played_cats = []
        tired_cats = []
        
        for cat in state.cats:
            if cat.energy < 15:
                tired_cats.append(cat.name)
                continue
            
            effectiveness = calculate_interaction_effectiveness(cat, "play")
            happiness_boost = int(20 * effectiveness)
            energy_cost = int(15 * effectiveness)
            
            cat.happiness = min(100, cat.happiness + happiness_boost)
            cat.hunger = min(100, cat.hunger + 10)
            cat.energy = max(0, cat.energy - energy_cost)
            cat.gain_experience(8)
            
            played_cats.append(cat.name)
        
        result = []
        if played_cats:
            result.append(f"🎾 Played with: {', '.join(played_cats)}!")
        if tired_cats:
            result.append(f"😴 Too tired to play: {', '.join(tired_cats)}")
        
        return " | ".join(result) if result else "No cats available to play!"
    
    def let_cats_sleep(self, state: GameState) -> str:
        """让所有猫咪睡觉"""
        if not state.cats:
            return "No cats to put to sleep!"
        
        # 设置所有猫咪为睡眠状态
        for cat in state.cats:
            cat.sleeping = True
        
        print("💤 Your cats are sleeping... zzz")
        time.sleep(2)  # 等待2秒
        
        # 唤醒猫咪并应用睡眠效果
        awakened_cats = []
        for cat in state.cats:
            cat.sleeping = False
            sleep_bonus = cat.get_personality_trait("sleep_bonus", 0)
            
            energy_restore = 30 + sleep_bonus
            hunger_increase = 15
            happiness_boost = 10
            
            cat.energy = min(100, cat.energy + energy_restore)
            cat.hunger = min(100, cat.hunger + hunger_increase)
            cat.happiness = min(100, cat.happiness + happiness_boost)
            cat.health = min(100, cat.health + 5)
            
            awakened_cats.append(f"{cat.name} (+{energy_restore} energy)")
        
        return f"😸 Cats woke up refreshed! {', '.join(awakened_cats)}"
    
    def pet_all_cats(self, state: GameState) -> str:
        """抚摸所有猫咪"""
        if not state.cats:
            return "No cats to pet!"
        
        petted_cats = []
        for cat in state.cats:
            effectiveness = calculate_interaction_effectiveness(cat, "pet")
            happiness_boost = int(15 * effectiveness)
            
            cat.happiness = min(100, cat.happiness + happiness_boost)
            cat.gain_experience(2)
            
            petted_cats.append(f"{cat.name} (+{happiness_boost} happiness)")
        
        return f"🖐️ Petted all cats! {', '.join(petted_cats)}"
    
    def add_new_cat(self, state: GameState) -> str:
        """添加新猫咪"""
        try:
            name = input("Enter new cat's name: ").strip()
            if not name:
                name = f"Cat{len(state.cats) + 1}"
            
            personality = random.choice(list(PERSONALITIES.keys()))
            new_cat = Cat(name, personality)
            new_cat.position = random.randint(0, TERMINAL_WIDTH - 7)
            
            state.add_cat(new_cat)
            
            personality_emoji = PERSONALITIES[personality]["emoji"]
            personality_desc = PERSONALITIES[personality]["description"]
            
            return f"🎉 {name} ({personality.title()} {personality_emoji}) has joined your terminal!\n   Trait: {personality_desc}"
        
        except (KeyboardInterrupt, EOFError):
            return "Cat addition cancelled."
    
    def remove_cat(self, state: GameState) -> str:
        """移除猫咪"""
        if not state.cats:
            return "No cats to remove!"
        
        try:
            print("Available cats:")
            for i, cat in enumerate(state.cats):
                print(f"  {i}: {cat.name} ({cat.personality.title()})")
            
            index_input = input("Enter cat index to remove: ").strip()
            if not index_input.isdigit():
                return "Invalid input! Please enter a number."
            
            index = int(index_input)
            if not validate_cat_index(state, index):
                return "Invalid cat index!"
            
            removed_cat = state.remove_cat(index)
            return f"😿 {removed_cat.name} has left the terminal..."
        
        except (KeyboardInterrupt, EOFError):
            return "Cat removal cancelled."
    
    def show_cats(self, state: GameState) -> str:
        """显示猫咪（这个命令主要用于刷新显示）"""
        return "Displaying current cats..."
    
    def show_statistics(self, state: GameState) -> str:
        """显示统计信息"""
        display_statistics(state)
        return ""  # 统计信息已经被打印
    
    def show_help(self, state: GameState) -> str:
        """显示帮助信息"""
        return """
🐱 MeowTerm - Enhanced Interactive Terminal Cats!

🌟 General Commands:
  feed       - Feed all cats
  play       - Play with all cats  
  sleep      - Let all cats sleep
  pet        - Pet all cats
  add-cat    - Add a new cat
  remove-cat - Remove a cat
  
🎯 Individual Cat Interactions:
  select <number> <action> - Interact with specific cat
  Available actions: feed, play, pet, heal
  Example: select 0 play
  
📊 Information:
  show       - Show current cats (default view)
  stats      - Show detailed statistics
  help       - Show this menu
  exit       - Exit and save game

💡 Tips:
- Each cat has unique personality affecting behavior
- Cats gain experience from interactions
- Random events happen over time
- Keep cats healthy, happy, and fed!
- Watch for energy levels - tired cats can't play!
"""
    
    def select_cat_interaction(self, state: GameState, cat_index: int = None, action: str = None) -> str:
        """与特定猫咪互动"""
        if cat_index is None or action is None:
            return "Usage: select <cat_number> <action>"
        
        if not validate_cat_index(state, cat_index):
            return f"Invalid cat number! Choose between 0 and {len(state.cats) - 1}"
        
        cat = state.get_cat(cat_index)
        return self._execute_individual_action(cat, action)
    
    def _execute_individual_action(self, cat: Cat, action: str) -> str:
        """执行对特定猫咪的动作"""
        if action == "feed":
            return self._individual_feed(cat)
        elif action == "play":
            return self._individual_play(cat)
        elif action == "pet":
            return self._individual_pet(cat)
        elif action == "heal":
            return self._individual_heal(cat)
        else:
            return f"Unknown action '{action}'. Available: feed, play, pet, heal"
    
    def _individual_feed(self, cat: Cat) -> str:
        """喂食特定猫咪"""
        effectiveness = calculate_interaction_effectiveness(cat, "feed")
        hunger_reduction = int(25 * effectiveness)
        happiness_boost = int(12 * effectiveness)
        
        cat.hunger = max(0, cat.hunger - hunger_reduction)
        cat.happiness = min(100, cat.happiness + happiness_boost)
        leveled_up = cat.gain_experience(5)
        
        result = f"🍽️ Fed {cat.name}! (-{hunger_reduction} hunger, +{happiness_boost} happiness)"
        if leveled_up:
            result += f" 🎉 {cat.name} leveled up to Level {cat.level}!"
        
        return result
    
    def _individual_play(self, cat: Cat) -> str:
        """与特定猫咪玩耍"""
        if cat.energy < 20:
            return f"😴 {cat.name} is too tired to play! (Energy: {cat.energy})"
        
        effectiveness = calculate_interaction_effectiveness(cat, "play")
        happiness_boost = int(25 * effectiveness)
        energy_cost = int(20 * effectiveness)
        hunger_increase = int(15 * effectiveness)
        
        cat.happiness = min(100, cat.happiness + happiness_boost)
        cat.energy = max(0, cat.energy - energy_cost)
        cat.hunger = min(100, cat.hunger + hunger_increase)
        leveled_up = cat.gain_experience(10)
        
        result = f"🎾 Played with {cat.name}! (+{happiness_boost} happiness, -{energy_cost} energy)"
        if leveled_up:
            result += f" 🎉 {cat.name} leveled up to Level {cat.level}!"
        
        return result
    
    def _individual_pet(self, cat: Cat) -> str:
        """抚摸特定猫咪"""
        effectiveness = calculate_interaction_effectiveness(cat, "pet")
        happiness_boost = int(18 * effectiveness)
        
        cat.happiness = min(100, cat.happiness + happiness_boost)
        leveled_up = cat.gain_experience(3)
        
        result = f"🖐️ Petted {cat.name}! (+{happiness_boost} happiness) Purr purr..."
        if leveled_up:
            result += f" 🎉 {cat.name} leveled up to Level {cat.level}!"
        
        return result
    
    def _individual_heal(self, cat: Cat) -> str:
        """治疗特定猫咪"""
        if cat.health >= 95:
            return f"💚 {cat.name} is already healthy! (Health: {cat.health})"
        
        healing_amount = random.randint(25, 40)
        cat.health = min(100, cat.health + healing_amount)
        
        return f"💊 Gave medicine to {cat.name}! (+{healing_amount} health) They feel much better!"
