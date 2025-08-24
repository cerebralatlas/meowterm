#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
事件系统 - 处理随机事件和特殊情况
"""

import random
from typing import Optional
from .models import Cat, GameState
from .config import (
    RANDOM_EVENT_PROBABILITY, 
    AVAILABLE_TOYS, 
    AVAILABLE_MOODS,
    XP_PER_LEVEL,
    PERSONALITIES
)


class EventManager:
    """事件管理器 - 处理所有随机事件"""
    
    def __init__(self):
        self.event_counter = 0
    
    def trigger_random_event(self, state: GameState) -> Optional[str]:
        """触发随机事件"""
        if not state.cats or random.random() >= RANDOM_EVENT_PROBABILITY:
            return None
        
        event_type = random.choice([
            "find_toy", "get_sick", "mood_change", 
            "level_up", "energy_boost", "friendship",
            "mischief", "recovery"
        ])
        
        cat = random.choice(state.cats)
        
        return self._execute_event(cat, event_type)
    
    def _execute_event(self, cat: Cat, event_type: str) -> str:
        """执行具体事件"""
        if event_type == "find_toy":
            return self._find_toy_event(cat)
        elif event_type == "get_sick":
            return self._get_sick_event(cat)
        elif event_type == "mood_change":
            return self._mood_change_event(cat)
        elif event_type == "level_up":
            return self._level_up_event(cat)
        elif event_type == "energy_boost":
            return self._energy_boost_event(cat)
        elif event_type == "friendship":
            return self._friendship_event(cat)
        elif event_type == "mischief":
            return self._mischief_event(cat)
        elif event_type == "recovery":
            return self._recovery_event(cat)
        
        return None
    
    def _find_toy_event(self, cat: Cat) -> Optional[str]:
        """找到玩具事件"""
        # 好奇的猫咪更容易找到玩具
        if (cat.personality == "curious" or 
            cat.get_personality_trait("find_items", False) or 
            random.random() < 0.3):
            
            toy = random.choice(AVAILABLE_TOYS)
            if toy not in cat.items:
                cat.items.append(toy)
                cat.happiness = min(100, cat.happiness + 15)
                cat.gain_experience(5)
                return f"🎁 {cat.name} found a {toy}! They're so excited!"
        
        return None
    
    def _get_sick_event(self, cat: Cat) -> Optional[str]:
        """生病事件"""
        if cat.health > 60:  # 只有健康的猫咪才会生病
            cat.health = max(30, cat.health - random.randint(15, 25))
            cat.energy = max(10, cat.energy - 20)
            return f"🤒 {cat.name} is feeling unwell and needs care..."
        return None
    
    def _mood_change_event(self, cat: Cat) -> Optional[str]:
        """心情变化事件"""
        old_mood = cat.mood
        new_mood = random.choice(AVAILABLE_MOODS)
        if new_mood != old_mood:
            cat.mood = new_mood
            
            # 根据新心情调整属性
            mood_effects = {
                "playful": ("happiness", 10),
                "sleepy": ("energy", -15),
                "curious": ("experience", 3),
                "grumpy": ("happiness", -10),
                "content": ("happiness", 5),
                "energetic": ("energy", 15)
            }
            
            if new_mood in mood_effects:
                attr, change = mood_effects[new_mood]
                if attr == "happiness":
                    cat.happiness = max(0, min(100, cat.happiness + change))
                elif attr == "energy":
                    cat.energy = max(0, min(100, cat.energy + change))
                elif attr == "experience":
                    cat.gain_experience(change)
            
            return f"😺 {cat.name} is feeling {new_mood} today!"
        return None
    
    def _level_up_event(self, cat: Cat) -> Optional[str]:
        """升级事件"""
        if cat.level < 20:
            xp_gain = random.randint(15, 30)
            leveled_up = cat.gain_experience(xp_gain)
            
            if leveled_up:
                return f"🎉 {cat.name} leveled up to Level {cat.level}! They feel accomplished!"
            else:
                return f"✨ {cat.name} gained {xp_gain} experience!"
        return None
    
    def _energy_boost_event(self, cat: Cat) -> Optional[str]:
        """能量提升事件"""
        if cat.energy < 80:
            boost = random.randint(20, 40)
            cat.energy = min(100, cat.energy + boost)
            return f"⚡ {cat.name} suddenly feels energetic! (+{boost} energy)"
        return None
    
    def _friendship_event(self, cat: Cat) -> Optional[str]:
        """友谊事件（针对友好个性）"""
        if cat.personality == "friendly":
            happiness_boost = random.randint(15, 25)
            cat.happiness = min(100, cat.happiness + happiness_boost)
            return f"😊 {cat.name} made a new friend and feels happier!"
        return None
    
    def _mischief_event(self, cat: Cat) -> Optional[str]:
        """捣蛋事件"""
        mischief_types = [
            "knocked over a plant",
            "unrolled all the toilet paper", 
            "hid your keys",
            "sat on your keyboard",
            "knocked things off the table"
        ]
        
        mischief = random.choice(mischief_types)
        
        # 脾气坏的猫更容易捣蛋，但也更开心
        if cat.personality == "grumpy":
            cat.happiness = min(100, cat.happiness + 20)
        else:
            cat.happiness = min(100, cat.happiness + 5)
        
        return f"😼 {cat.name} {mischief}! Mischievous little one..."
    
    def _recovery_event(self, cat: Cat) -> Optional[str]:
        """恢复事件"""
        if cat.health < 70:
            recovery = random.randint(10, 25)
            cat.health = min(100, cat.health + recovery)
            return f"💚 {cat.name} is feeling better! Health restored by {recovery}"
        return None
    
    def check_critical_conditions(self, cat: Cat) -> Optional[str]:
        """检查关键状态并触发相应事件"""
        warnings = []
        
        if cat.health < 20:
            warnings.append(f"⚠️ {cat.name} is in critical health condition!")
        
        if cat.hunger > 90:
            warnings.append(f"🍽️ {cat.name} is extremely hungry!")
            # 自动降低健康和开心度
            cat.health = max(10, cat.health - 5)
            cat.happiness = max(0, cat.happiness - 10)
        
        if cat.happiness < 10:
            warnings.append(f"😢 {cat.name} is very depressed!")
            # 影响健康
            cat.health = max(20, cat.health - 3)
        
        if cat.energy < 10:
            warnings.append(f"💤 {cat.name} is exhausted and needs rest!")
        
        return " | ".join(warnings) if warnings else None
    
    def apply_personality_passive_effects(self, cat: Cat):
        """应用个性的被动效果"""
        personality = cat.personality
        
        if personality == "lazy":
            # 懒惰的猫咪能量恢复更快，但饥饿也更快
            if not cat.sleeping:
                cat.energy = min(100, cat.energy + 1)
            cat.hunger = min(100, cat.hunger + 0.5)
            
        elif personality == "active":
            # 活跃的猫咪消耗更多能量，但开心度增加
            cat.energy = max(0, cat.energy - 0.8)
            cat.happiness = min(100, cat.happiness + 0.3)
            
        elif personality == "friendly":
            # 友好的猫咪开心度缓慢增加
            cat.happiness = min(100, cat.happiness + 0.2)
            
        elif personality == "grumpy":
            # 脾气坏的猫咪饥饿更快，但不容易生病
            hunger_rate = cat.get_personality_trait("hunger_rate", 1.0)
            cat.hunger = min(100, cat.hunger + (0.5 * hunger_rate))
            cat.health = min(100, cat.health + 0.1)  # 稍微恢复健康
    
    def simulate_time_passage(self, state: GameState):
        """模拟时间流逝的效果"""
        for cat in state.cats:
            # 应用个性被动效果
            self.apply_personality_passive_effects(cat)
            
            # 检查关键状态
            warning = self.check_critical_conditions(cat)
            if warning and not hasattr(state, 'warnings'):
                state.warnings = []
            if warning:
                state.warnings.append(warning)
            
            # 睡觉时的恢复效果
            if cat.sleeping:
                sleep_bonus = cat.get_personality_trait("sleep_bonus", 0)
                cat.energy = min(100, cat.energy + (3 + sleep_bonus))
                cat.health = min(100, cat.health + 1)
                cat.hunger = min(100, cat.hunger + 2)  # 睡觉时也会饿
