#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏主循环 - 处理游戏的主要逻辑和状态管理
"""

import time
import threading
from typing import Optional
from .models import GameState
from .cat_logic import display_game_screen, update_cat_movement
from .events import EventManager
from .commands import CommandHandler
from .config import REFRESH_RATE, EVENT_CHECK_INTERVAL


class MeowTermGame:
    """MeowTerm游戏主类"""
    
    def __init__(self):
        self.state = GameState.load_from_file()
        self.event_manager = EventManager()
        self.command_handler = CommandHandler()
        self.stop_event = threading.Event()
        self.animation_thread = None
        self.running = False
    
    def start(self):
        """启动游戏"""
        print("🐱 Welcome to MeowTerm! Loading your cats...")
        time.sleep(1)
        
        self.running = True
        self._start_animation_thread()
        self._main_game_loop()
    
    def stop(self):
        """停止游戏"""
        self.running = False
        if self.animation_thread and self.animation_thread.is_alive():
            self.stop_event.set()
            self.animation_thread.join(timeout=2)
        
        self.state.save_to_file()
        print("👋 Bye! Your cats' state has been saved. See you soon! 🐱")
    
    def _start_animation_thread(self):
        """启动动画线程"""
        self.stop_event.clear()
        self.animation_thread = threading.Thread(
            target=self._animation_loop,
            daemon=True
        )
        self.animation_thread.start()
    
    def _animation_loop(self):
        """动画循环 - 在单独线程中运行"""
        event_counter = 0
        
        while not self.stop_event.is_set() and self.running:
            try:
                # 更新猫咪移动
                for cat in self.state.cats:
                    update_cat_movement(cat)
                
                # 应用时间流逝效果
                self.event_manager.simulate_time_passage(self.state)
                
                # 定期检查随机事件
                event_counter += 1
                if event_counter % EVENT_CHECK_INTERVAL == 0:
                    event_message = self.event_manager.trigger_random_event(self.state)
                    if event_message:
                        self.state.last_event = event_message
                
                time.sleep(REFRESH_RATE)
                
            except Exception as e:
                print(f"Animation error: {e}")
                break
    
    def _main_game_loop(self):
        """主游戏循环"""
        try:
            while self.running:
                # 显示游戏界面
                display_game_screen(self.state)
                
                # 显示最近的事件
                self._display_recent_events()
                
                # 显示警告信息
                self._display_warnings()
                
                # 获取用户输入
                try:
                    user_input = input("> ").strip()
                except (KeyboardInterrupt, EOFError):
                    break
                
                # 处理退出命令
                if user_input.lower() == "exit":
                    break
                
                # 执行命令
                if user_input:
                    result = self.command_handler.execute_command(self.state, user_input)
                    if result:
                        print(result)
                
                # 短暂暂停
                time.sleep(0.1)
        
        except KeyboardInterrupt:
            pass
        finally:
            self.stop()
    
    def _display_recent_events(self):
        """显示最近发生的事件"""
        if hasattr(self.state, 'last_event') and self.state.last_event:
            print(f"📰 {self.state.last_event}")
            delattr(self.state, 'last_event')
    
    def _display_warnings(self):
        """显示警告信息"""
        if hasattr(self.state, 'warnings') and self.state.warnings:
            for warning in self.state.warnings:
                print(warning)
            delattr(self.state, 'warnings')
    
    def save_game(self):
        """手动保存游戏"""
        self.state.save_to_file()
        return "💾 Game saved successfully!"
    
    def get_game_info(self) -> dict:
        """获取游戏基本信息"""
        stats = self.state.get_statistics()
        return {
            "total_cats": len(self.state.cats),
            "day": self.state.day_counter,
            "running": self.running,
            "stats": stats
        }
    
    def add_debug_cat(self, name: str = None, personality: str = None):
        """调试用：添加猫咪"""
        from models import Cat
        import random
        
        if not name:
            name = f"DebugCat{len(self.state.cats) + 1}"
        
        if not personality:
            from config import PERSONALITIES
            personality = random.choice(list(PERSONALITIES.keys()))
        
        cat = Cat(name, personality)
        self.state.add_cat(cat)
        return f"Debug: Added {name} ({personality})"
    
    def simulate_time_skip(self, hours: int = 1):
        """调试用：跳过时间"""
        for _ in range(hours * 60):  # 模拟小时
            self.event_manager.simulate_time_passage(self.state)
            
            # 有机会触发事件
            if _ % 10 == 0:
                event = self.event_manager.trigger_random_event(self.state)
                if event:
                    print(f"Time Skip Event: {event}")
        
        return f"Simulated {hours} hour(s) of time passage"
    
    def get_cat_status(self, cat_index: int) -> Optional[dict]:
        """获取特定猫咪的状态"""
        cat = self.state.get_cat(cat_index)
        if cat:
            return {
                "name": cat.name,
                "personality": cat.personality,
                "level": cat.level,
                "experience": cat.experience,
                "health": cat.health,
                "energy": cat.energy,
                "hunger": cat.hunger,
                "happiness": cat.happiness,
                "mood": cat.mood,
                "items": cat.items,
                "sleeping": cat.sleeping
            }
        return None
    
    def emergency_heal_all(self):
        """紧急治疗所有猫咪（调试用）"""
        healed_cats = []
        for cat in self.state.cats:
            if cat.health < 100:
                cat.health = 100
                cat.energy = 100
                cat.hunger = 0
                cat.happiness = 100
                healed_cats.append(cat.name)
        
        return f"Emergency heal applied to: {', '.join(healed_cats)}" if healed_cats else "All cats are already healthy"


def create_game() -> MeowTermGame:
    """工厂函数：创建游戏实例"""
    return MeowTermGame()


def run_game():
    """运行游戏的便捷函数"""
    game = create_game()
    game.start()


if __name__ == "__main__":
    run_game()
