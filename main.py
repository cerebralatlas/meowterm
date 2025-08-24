#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MeowTerm - Interactive Terminal Cats
主入口文件 - 启动游戏的入口点
"""

from meowterm.game import run_game


def main():
    """主函数 - 游戏入口点"""
    try:
        print("🐱 MeowTerm - Interactive Terminal Cats")
        print("Loading modules...")
        run_game()
    except KeyboardInterrupt:
        print("\n👋 Game interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Game error: {e}")
        print("Please check your installation and try again.")


if __name__ == "__main__":
    main()
