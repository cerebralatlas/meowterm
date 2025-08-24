#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
猫咪逻辑 - 包含猫咪显示、表情、移动等相关逻辑
"""

import os
import random
from typing import List
from .models import Cat, GameState
from .config import PERSONALITIES, EXPRESSIONS, TERMINAL_WIDTH


def clear_screen():
    """清屏"""
    os.system("cls" if os.name == "nt" else "clear")


def get_cat_expression(cat: Cat) -> str:
    """根据猫咪状态返回表情"""
    if cat.sleeping:
        return EXPRESSIONS["sleeping"]
    elif cat.health < 30:
        return EXPRESSIONS["sick"]
    elif cat.happiness > 80:
        return EXPRESSIONS["very_happy"]
    elif cat.happiness < 20:
        return EXPRESSIONS["sad"]
    elif cat.hunger > 80:
        return EXPRESSIONS["hungry"]
    else:
        return random.choice(EXPRESSIONS["normal"])


def render_cat(cat: Cat) -> str:
    """渲染单只猫咪的ASCII艺术"""
    personality_emoji = PERSONALITIES.get(cat.personality, {}).get("emoji", "🐱")
    expression = get_cat_expression(cat)
    
    return (
        " " * cat.position + " /\\_/\\\n" +
        " " * cat.position + f"( {expression} )\n" +
        " " * cat.position + f" > ^ <  {personality_emoji}"
    )


def display_cat_info(cat: Cat, index: int) -> List[str]:
    """显示猫咪的详细信息"""
    personality_name = cat.personality.title()
    info_lines = [
        f"   Name: {cat.name} ({personality_name})",
        f"   Level {cat.level} | XP: {cat.experience}/100",
        f"   Health: {cat.health} | Energy: {cat.energy}",
        f"   Hunger: {cat.hunger} | Happiness: {cat.happiness}"
    ]
    
    # 显示特殊状态
    status_info = []
    if cat.sleeping:
        status_info.append("💤 Sleeping...")
    if cat.health < 50:
        status_info.append("🤒 Not feeling well...")
    if cat.energy < 20:
        status_info.append("😴 Very tired...")
    if cat.items:
        status_info.append(f"🎁 Items: {', '.join(cat.items)}")
    
    if status_info:
        info_lines.extend([f"   {status}" for status in status_info])
    
    return info_lines


def display_game_screen(state: GameState):
    """显示游戏主屏幕"""
    clear_screen()
    print(f"🏠 Day {state.day_counter} - Your Cat Colony\n")
    
    for i, cat in enumerate(state.cats):
        cat_lines = render_cat(cat).split('\n')
        print(f"[{i}]{cat_lines[0]}")  # 第一行包含编号
        for line in cat_lines[1:]:     # 其他行需要对齐到编号位置
            print(f"   {line}")         # 3个空格对齐到编号后
        info_lines = display_cat_info(cat, i)
        for line in info_lines:
            print(line)
        print()
    
    print("💡 Type 'help' for commands or 'select <number> <action>' to interact with specific cat\n")


def update_cat_movement(cat: Cat):
    """更新猫咪移动逻辑"""
    if cat.sleeping:
        return
    
    # 个性影响移动速度
    move_speed = cat.get_personality_trait("move_speed", 1.0)
    
    if random.random() < move_speed:
        cat.position += cat.direction
        if cat.position <= 0 or cat.position >= TERMINAL_WIDTH - 7:
            cat.direction *= -1


def get_cat_health_status(cat: Cat) -> str:
    """获取猫咪健康状态描述"""
    if cat.health >= 90:
        return "Excellent"
    elif cat.health >= 70:
        return "Good"
    elif cat.health >= 50:
        return "Fair"
    elif cat.health >= 30:
        return "Poor"
    else:
        return "Critical"


def get_cat_mood_emoji(mood: str) -> str:
    """根据心情返回对应的表情符号"""
    mood_emojis = {
        "playful": "😸",
        "sleepy": "😴",
        "curious": "🤔",
        "grumpy": "😾",
        "content": "😌",
        "energetic": "⚡",
        "neutral": "😐"
    }
    return mood_emojis.get(mood, "😐")


def calculate_interaction_effectiveness(cat: Cat, interaction_type: str) -> float:
    """计算互动效果的倍数（基于个性）"""
    base_effectiveness = 1.0
    
    if interaction_type == "feed":
        if cat.personality == "grumpy":
            return base_effectiveness * 0.8  # 脾气坏的猫不容易满足
        elif cat.personality == "friendly":
            return base_effectiveness * 1.2  # 友好的猫更容易满足
    
    elif interaction_type == "play":
        if cat.personality == "active":
            return base_effectiveness * 1.3  # 活跃的猫更喜欢玩耍
        elif cat.personality == "lazy":
            return base_effectiveness * 0.7  # 懒惰的猫不太喜欢玩耍
    
    elif interaction_type == "pet":
        if cat.personality == "friendly":
            bonus = cat.get_personality_trait("happiness_boost", 0)
            return base_effectiveness * (1.0 + bonus / 10)
    
    return base_effectiveness


def display_statistics(state: GameState):
    """显示详细统计信息"""
    stats = state.get_statistics()
    
    print("\n📊 Colony Statistics:")
    print(f"   Total Cats: {stats['total_cats']}")
    print(f"   Day: {stats['day']}")
    
    if stats['total_cats'] > 0:
        print(f"   Average Happiness: {stats['avg_happiness']:.1f}")
        print(f"   Average Hunger: {stats['avg_hunger']:.1f}")
        print(f"   Average Health: {stats['avg_health']:.1f}")
        print(f"   Average Level: {stats['avg_level']:.1f}")
        
        print("   Personality Distribution:")
        for personality, count in stats['personality_distribution'].items():
            emoji = PERSONALITIES.get(personality, {}).get("emoji", "🐱")
            print(f"     {personality.title()}: {count} {emoji}")


def validate_cat_index(state: GameState, index: int) -> bool:
    """验证猫咪索引是否有效"""
    return 0 <= index < len(state.cats)
