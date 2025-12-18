#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
训练工具函数模块
包含通用的训练函数和辅助工具
"""

import os
import sys
import argparse
from ultralytics import YOLO
import torch

def get_device_info():
    """获取设备信息，优先使用GPU"""
    if torch.cuda.is_available():
        # 优先使用第一个GPU
        device = 0
        device_str = f"GPU (CUDA) - {torch.cuda.get_device_name(0)}"
        print(f"检测到CUDA设备，优先使用GPU进行训练")
    else:
        device = 'cpu'
        device_str = "CPU"
        print(f"未检测到CUDA设备，使用CPU进行训练")
    return device, device_str

def train_model_generic(data_yaml, base_model, epochs, imgsz, batch, name, project):
    """通用模型训练函数
    
    Args:
        data_yaml (str): 数据集配置文件路径
        base_model (str): 基础模型路径
        epochs (int): 训练轮数
        imgsz (int): 图像尺寸
        batch (int): 批次大小
        name (str): 实验名称
        project (str): 输出项目目录
    """
    print(f"开始训练 {name} 模型...")
    
    # 检查数据集配置文件
    if not os.path.exists(data_yaml):
        print(f"错误: 找不到数据集配置文件 {data_yaml}")
        return False
    
    # 检查基础模型
    if not os.path.exists(base_model):
        print(f"错误: 找不到基础模型 {base_model}")
        return False
    
    try:
        # 加载预训练模型
        model = YOLO(base_model)
        
        # 显示设备信息
        device, device_str = get_device_info()
        print(f"使用设备: {device_str}")
        
        # 训练模型
        results = model.train(
            data=data_yaml,
            epochs=epochs,
            imgsz=imgsz,
            batch=batch,
            name=name,
            project=project,
            device=device
        )
        
        print(f"{name} 模型训练完成!")
        print(f"模型保存在: {os.path.join(project, name)}/")
        return True
        
    except Exception as e:
        print(f"训练过程中出现错误: {e}")
        return False

def create_training_parser(description):
    """创建训练参数解析器"""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('--epochs', type=int, default=100, help='训练轮数 (默认: 100)')
    parser.add_argument('--imgsz', type=int, default=640, help='图像尺寸 (默认: 640)')
    parser.add_argument('--batch', type=int, default=16, help='批次大小 (默认: 16)')
    parser.add_argument('--model', type=str, default='yolo11n.pt', 
                       help='基础模型 (默认: yolo11n.pt)')
    return parser

def get_base_model_path(model_name):
    """获取基础模型路径"""
    return f"train/base_model/{model_name}"

def print_training_summary(name, project, success):
    """打印训练结果摘要"""
    if success:
        print("\n🎉 训练成功完成!")
        print("要使用新训练的模型，请将以下文件复制到 model/ 目录:")
        print(f"  cp {os.path.join(project, name)}/weights/best.pt model/{name.split('_')[0]}.pt")
    else:
        print("\n❌ 训练失败，请检查错误信息")
        sys.exit(1)
