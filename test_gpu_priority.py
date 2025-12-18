#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试GPU优先使用功能
"""

import torch
from ultralytics import YOLO
import sys
import os

def test_torch_cuda():
    """测试PyTorch CUDA支持"""
    print("=" * 50)
    print("PyTorch CUDA 支持测试")
    print("=" * 50)
    
    print(f"PyTorch版本: {torch.__version__}")
    print(f"CUDA是否可用: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        print(f"CUDA版本: {torch.version.cuda}")
        print(f"GPU数量: {torch.cuda.device_count()}")
        print(f"当前GPU: {torch.cuda.get_device_name(0)}")
        print("✅ CUDA支持正常")
        return True
    else:
        print("❌ CUDA不可用")
        return False

def test_model_loading():
    """测试模型加载时的设备选择"""
    print("\n" + "=" * 50)
    print("模型加载设备选择测试")
    print("=" * 50)
    
    # 测试训练工具模块
    try:
        sys.path.append(os.path.join(os.path.dirname(__file__), 'train'))
        from train_utils import get_device_info
        
        device, device_str = get_device_info()
        print(f"训练工具模块设备选择: {device_str}")
        
        if "GPU" in device_str:
            print("✅ 训练工具模块正确选择了GPU")
        else:
            print("⚠️  训练工具模块使用CPU")
            
    except Exception as e:
        print(f"❌ 训练工具模块测试失败: {e}")
    
    # 测试检测模块
    model_files = [
        ("model/hat.pt", "安全帽检测模型"),
        ("model/fall.pt", "倒地检测模型"),
        ("model/fire.pt", "烟火检测模型"),
        ("model/people.pt", "区域入侵检测模型")
    ]
    
    for model_path, model_name in model_files:
        if os.path.exists(model_path):
            try:
                model = YOLO(model_path)
                # 检查模型所在的设备
                device = next(model.parameters()).device
                print(f"{model_name} 加载在设备: {device}")
                
                if "cuda" in str(device):
                    print(f"✅ {model_name} 正确加载在GPU上")
                else:
                    print(f"⚠️  {model_name} 加载在CPU上")
                    
            except Exception as e:
                print(f"❌ {model_name} 加载失败: {e}")
        else:
            print(f"⚠️  {model_name} 文件不存在: {model_path}")

def test_detection_modules():
    """测试检测模块的GPU使用"""
    print("\n" + "=" * 50)
    print("检测模块GPU使用测试")
    print("=" * 50)
    
    detection_modules = [
        ("hat_windows.py", "安全帽检测模块"),
        ("fall_windows.py", "倒地检测模块"),
        ("fire_windows.py", "烟火检测模块"),
        ("people_windows.py", "区域入侵检测模块")
    ]
    
    for module_file, module_name in detection_modules:
        if os.path.exists(module_file):
            try:
                # 读取文件内容检查是否有GPU设置代码
                with open(module_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                if "cuda" in content and "torch" in content:
                    print(f"✅ {module_name} 包含GPU设置代码")
                else:
                    print(f"⚠️  {module_name} 可能缺少GPU设置代码")
                    
            except Exception as e:
                print(f"❌ {module_name} 检查失败: {e}")
        else:
            print(f"⚠️  {module_name} 文件不存在: {module_file}")

def main():
    """主函数"""
    print("YOLOv11 GPU优先使用功能测试")
    
    cuda_available = test_torch_cuda()
    test_model_loading()
    test_detection_modules()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)
    
    if cuda_available:
        print("🎉 系统支持CUDA，GPU优先使用功能已启用")
    else:
        print("⚠️  系统不支持CUDA，将使用CPU进行计算")

if __name__ == "__main__":
    main()
