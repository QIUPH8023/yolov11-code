#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
演示如何使用自定义训练参数
"""

import os
import sys
import subprocess

def demo_custom_parameters():
    """演示自定义训练参数的使用"""
    print("=" * 60)
    print("YOLOv11 自定义训练参数演示")
    print("=" * 60)
    
    # 获取当前目录
    train_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 定义演示命令
    demo_commands = [
        {
            "description": "1. 使用默认参数训练安全帽检测模型",
            "command": "python train_hat.py"
        },
        {
            "description": "2. 使用自定义参数训练（较少轮数，较小批次）",
            "command": "python train_hat.py --epochs 50 --batch 8"
        },
        {
            "description": "3. 使用不同的基础模型训练",
            "command": "python train_hat.py --model yolo11s.pt --epochs 30"
        },
        {
            "description": "4. 使用较小图像尺寸训练以节省内存",
            "command": "python train_hat.py --imgsz 320 --batch 32"
        }
    ]
    
    # 显示所有演示命令
    for demo in demo_commands:
        print(f"\n{demo['description']}")
        print(f"命令: {demo['command']}")
    
    print(f"\n" + "=" * 60)
    print("注意：以上命令仅作演示用途，实际运行需要相应的数据集和模型文件。")
    print("请根据实际需求调整参数。")

def show_help():
    """显示帮助信息"""
    print("=" * 60)
    print("训练脚本帮助信息")
    print("=" * 60)
    
    help_commands = [
        "python train_hat.py --help",
        "python train_fall.py --help",
        "python train_fire.py --help",
        "python train_people.py --help"
    ]
    
    for command in help_commands:
        print(f"\n查看帮助信息: {command}")

def main():
    """主函数"""
    print("YOLOv11 训练参数使用演示")
    
    demo_custom_parameters()
    print()
    show_help()
    
    print(f"\n" + "=" * 60)
    print("演示完成")

if __name__ == "__main__":
    main()
