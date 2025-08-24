#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据模型 - 包含猫咪和游戏状态的数据结构
"""

import json
import os
import random
from typing import Dict, List, Any
from .config import STATE_FILE, PERSONALITIES


class Cat:
    """猫咪类 - 表示一只猫咪的所有属性"""
    
    def __init__(self, name: str, personality: str = None):
        self.name = name
        self.personality = personality or random.choice(list(PERSONALITIES.keys()))
        self.hunger = 50
        self.happiness = 50
        self.sleeping = False
        self.position = random.randint(0, 53)  # TERMINAL_WIDTH - 7
        self.direction = random.choice([-1, 1])
        self.level = 1
        self.experience = 0
        self.health = 100
        self.energy = 100
        self.mood = "neutral"
        self.items = []
    
    def to_dict(self) -> Dict[str, Any]:
        """将猫咪数据转换为字典"""
        return {
            "name": self.name,
            "personality": self.personality,
            "hunger": self.hunger,
            "happiness": self.happiness,
            "sleeping": self.sleeping,
            "position": self.position,
            "direction": self.direction,
            "level": self.level,
            "experience": self.experience,
            "health": self.health,
            "energy": self.energy,
            "mood": self.mood,
            "items": self.items
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Cat':
        """从字典创建猫咪对象"""
        cat = cls(data["name"], data.get("personality", "friendly"))
        cat.hunger = data.get("hunger", 50)
        cat.happiness = data.get("happiness", 50)
        cat.sleeping = data.get("sleeping", False)
        cat.position = data.get("position", 0)
        cat.direction = data.get("direction", 1)
        cat.level = data.get("level", 1)
        cat.experience = data.get("experience", 0)
        cat.health = data.get("health", 100)
        cat.energy = data.get("energy", 100)
        cat.mood = data.get("mood", "neutral")
        cat.items = data.get("items", [])
        return cat
    
    def get_personality_trait(self, trait: str, default=None):
        """获取个性特征值"""
        return PERSONALITIES.get(self.personality, {}).get(trait, default)
    
    def gain_experience(self, amount: int):
        """获得经验值并检查是否升级"""
        self.experience += amount
        leveled_up = False
        
        while self.experience >= 100 and self.level < 20:
            self.experience -= 100
            self.level += 1
            leveled_up = True
        
        return leveled_up


class GameState:
    """游戏状态类 - 管理整个游戏的状态"""
    
    def __init__(self):
        self.cats: List[Cat] = []
        self.achievements = []
        self.day_counter = 1
        self.total_play_time = 0
        self.last_event = None
    
    def add_cat(self, cat: Cat):
        """添加一只猫咪"""
        self.cats.append(cat)
    
    def remove_cat(self, index: int) -> Cat:
        """移除指定索引的猫咪"""
        if 0 <= index < len(self.cats):
            return self.cats.pop(index)
        return None
    
    def get_cat(self, index: int) -> Cat:
        """获取指定索引的猫咪"""
        if 0 <= index < len(self.cats):
            return self.cats[index]
        return None
    
    def to_dict(self) -> Dict[str, Any]:
        """将游戏状态转换为字典"""
        return {
            "cats": [cat.to_dict() for cat in self.cats],
            "achievements": self.achievements,
            "day_counter": self.day_counter,
            "total_play_time": self.total_play_time
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'GameState':
        """从字典创建游戏状态对象"""
        state = cls()
        state.cats = [Cat.from_dict(cat_data) for cat_data in data.get("cats", [])]
        state.achievements = data.get("achievements", [])
        state.day_counter = data.get("day_counter", 1)
        state.total_play_time = data.get("total_play_time", 0)
        return state
    
    def save_to_file(self):
        """保存状态到文件"""
        try:
            with open(STATE_FILE, "w") as f:
                json.dump(self.to_dict(), f, indent=2)
        except Exception as e:
            print(f"Failed to save state: {e}")
    
    @classmethod
    def load_from_file(cls) -> 'GameState':
        """从文件加载状态"""
        if os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r") as f:
                    data = json.load(f)
                return cls.from_dict(data)
            except Exception as e:
                print(f"Failed to load state: {e}")
        
        # 返回默认状态
        return cls.create_default_state()
    
    @classmethod
    def create_default_state(cls) -> 'GameState':
        """创建默认游戏状态"""
        state = cls()
        default_cat = Cat("Meowster", "friendly")
        state.add_cat(default_cat)
        return state
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取游戏统计信息"""
        if not self.cats:
            return {"total_cats": 0}
        
        stats = {
            "total_cats": len(self.cats),
            "day": self.day_counter,
            "avg_happiness": sum(cat.happiness for cat in self.cats) / len(self.cats),
            "avg_hunger": sum(cat.hunger for cat in self.cats) / len(self.cats),
            "avg_health": sum(cat.health for cat in self.cats) / len(self.cats),
            "avg_level": sum(cat.level for cat in self.cats) / len(self.cats),
            "personality_distribution": {}
        }
        
        # 计算个性分布
        for cat in self.cats:
            personality = cat.personality
            stats["personality_distribution"][personality] = \
                stats["personality_distribution"].get(personality, 0) + 1
        
        return stats
