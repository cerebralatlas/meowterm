#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置文件 - 包含所有常量和配置项
"""

# 游戏配置
STATE_FILE = "cat_state_ultimate.json"
TERMINAL_WIDTH = 60
REFRESH_RATE = 0.3  # 动画刷新间隔

# 猫咪个性特征
PERSONALITIES = {
    "lazy": {
        "sleep_bonus": 10, 
        "move_speed": 0.5, 
        "emoji": "😴",
        "description": "Loves to sleep and moves slowly"
    },
    "active": {
        "energy_bonus": 15, 
        "move_speed": 1.5, 
        "emoji": "⚡",
        "description": "High energy and moves quickly"
    },
    "curious": {
        "explore_bonus": 20, 
        "find_items": True, 
        "emoji": "🔍",
        "description": "Explores and finds items"
    },
    "friendly": {
        "social_bonus": 15, 
        "happiness_boost": 2, 
        "emoji": "😊",
        "description": "Loves attention and social interaction"
    },
    "grumpy": {
        "hunger_rate": 1.2, 
        "hard_to_please": True, 
        "emoji": "😾",
        "description": "Difficult to please and gets hungry faster"
    }
}

# 随机事件配置
RANDOM_EVENT_PROBABILITY = 0.05  # 5% 概率
EVENT_CHECK_INTERVAL = 20  # 每20个动画周期检查一次事件

# 玩具和物品
AVAILABLE_TOYS = ["yarn ball", "feather toy", "catnip mouse", "laser pointer", "cardboard box", "bell toy"]

# 心情状态
AVAILABLE_MOODS = ["playful", "sleepy", "curious", "grumpy", "content", "energetic"]

# 经验和升级配置
XP_PER_LEVEL = 100
MAX_LEVEL = 20

# ASCII 艺术
CAT_ASCII = r" /\_/\ \n( o.o )\n > ^ < "

# 表情配置
EXPRESSIONS = {
    "sleeping": "-.-",
    "very_happy": "^.^",
    "sad": "T.T", 
    "hungry": "@.@",
    "sick": "x.x",
    "normal": ["o.o", "o_o", "~.~"]
}
