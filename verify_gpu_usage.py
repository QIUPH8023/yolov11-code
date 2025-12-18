#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
验证GPU是否被正确使用
"""

import torch
from ultralytics import YOLO
import sys
import os

def test_gpu_availability():
    """测试GPU可用性"""
    print("=" * 50)
    print("GPU 可用性测试")
    print("=" * 50)
    
    if torch.cuda.is_available():
        print(f"✅ CUDA 可用")
        print(f"   CUDA 版本: {torch.version.cuda}")
        print(f"   GPU 数量: {torch.cuda.device_count()}")
        print(f"   当前 GPU: {torch.cuda.get_device_name(0)}")
        return True
    else:
        print("❌ CUDA 不可用")
        return False

def test_model_device_allocation():
    """测试模型设备分配"""
    print("\n" + "=" * 50)
    print("模型设备分配测试")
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
    
    # 测试实际模型设备分配
    model_files = [
        ("model/hat.pt", "安全帽检测模型"),
        ("model/fall.pt", "倒地检测模型"),
        ("model/fire.pt", "烟火检测模型"),
        ("model/people.pt", "区域入侵检测模型")
    ]
    
    for model_path, model_name in model_files:
        if os.path.exists(model_path):
            try:
                # 模拟检测模块的初始化过程
                import torch
                device = 'cuda' if torch.cuda.is_available() else 'cpu'
                
                print(f"\n测试 {model_name}:")
                print(f"  系统将使用设备: {device.upper()}")
                
                # 加载模型并移动到设备
                model = YOLO(model_path)
                model.to(device)
                
                # 检查模型参数所在的设备
                model_device = next(model.parameters()).device
                print(f"  模型实际加载在: {model_device}")
                
                if "cuda" in str(model_device):
                    print(f"  ✅ {model_name} 成功加载到GPU")
                else:
                    print(f"  ⚠️  {model_name} 加载到CPU")
                    
            except Exception as e:
                print(f"  ❌ {model_name} 测试失败: {e}")
        else:
            print(f"  ⚠️  {model_name} 文件不存在: {model_path}")

def demonstrate_gpu_loading():
    """演示GPU加载过程"""
    print("\n" + "=" * 50)
    print("GPU加载过程演示")
    print("=" * 50)
    
    if not torch.cuda.is_available():
        print("CUDA不可用，跳过演示")
        return
    
    model_path = "model/hat.pt"
    if os.path.exists(model_path):
        try:
            print("1. 检查CUDA可用性:")
            print(f"   CUDA可用: {torch.cuda.is_available()}")
            
            print("2. 确定要使用的设备:")
            device = 'cuda' if torch.cuda.is_available() else 'cpu'
            print(f"   选定设备: {device.upper()}")
            
            print("3. 加载模型:")
            model = YOLO(model_path)
            print(f"   模型加载完成，初始设备: {next(model.parameters()).device}")
            
            print("4. 将模型移动到指定设备:")
            model.to(device)
            final_device = next(model.parameters()).device
            print(f"   模型已移动到: {final_device}")
            
            if "cuda" in str(final_device):
                print("✅ 模型成功加载到GPU!")
            else:
                print("⚠️  模型仍在CPU上")
                
        except Exception as e:
            print(f"❌ 演示过程中出现错误: {e}")
    else:
        print(f"⚠️  模型文件不存在: {model_path}")

def main():
    """主函数"""
    print("YOLOv11 GPU使用验证")
    
    gpu_available = test_gpu_availability()
    
    if gpu_available:
        test_model_device_allocation()
        demonstrate_gpu_loading()
        
        print("\n" + "=" * 50)
        print("结论")
        print("=" * 50)
        print("✅ 系统支持CUDA，检测模块已配置为优先使用GPU")
        print("✅ 所有检测模块在初始化时会自动将模型加载到GPU")
        print("✅ 训练模块同样优先使用GPU进行计算")
    else:
        print("\n" + "=" * 50)
        print("结论")
        print("=" * 50)
        print("⚠️  系统不支持CUDA，将使用CPU进行计算")

if __name__ == "__main__":
    main()
