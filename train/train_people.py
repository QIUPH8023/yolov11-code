#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
区域入侵检测模型训练脚本
"""

import os
import sys
# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from train_utils import train_model_generic, create_training_parser, get_base_model_path, print_training_summary

def train_people_model(epochs=100, imgsz=640, batch=16, model='yolo11n.pt'):
    """训练区域入侵检测模型"""
    # 切换到项目根目录
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(project_root)
    
    # 设置训练参数
    data_yaml = "train/dataset_people/data.yaml"
    base_model = get_base_model_path(model)
    name = "people_detection"
    project = "train/output_model"
    
    # 调用通用训练函数
    return train_model_generic(data_yaml, base_model, epochs, imgsz, batch, name, project)

def main():
    """主函数"""
    print("=" * 50)
    print("YOLOv11 区域入侵检测模型训练")
    print("=" * 50)
    
    # 解析命令行参数
    parser = create_training_parser("YOLOv11 区域入侵检测模型训练")
    args = parser.parse_args()
    
    # 训练模型
    success = train_people_model(args.epochs, args.imgsz, args.batch, args.model)
    
    # 打印结果摘要
    print_training_summary("people_detection", "train/output_model", success)

if __name__ == "__main__":
    main()
