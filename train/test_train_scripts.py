#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试训练脚本是否正确
"""

import os
import sys

def test_script_exists():
    """测试训练脚本是否存在"""
    scripts = [
        'train_hat.py',
        'train_fall.py',
        'train_fire.py',
        'train_people.py',
        'train_all.py'
    ]
    
    print("测试训练脚本是否存在...")
    all_exist = True
    
    for script in scripts:
        if os.path.exists(script):
            print(f"✅ {script} 存在")
        else:
            print(f"❌ {script} 不存在")
            all_exist = False
    
    return all_exist

def test_dataset_config():
    """测试数据集配置文件"""
    datasets = [
        'dataset_hat/data.yaml',
        'dataset_fall/data.yaml',
        'dataset_fire/data.yaml',
        'dataset_people/data.yaml'
    ]
    
    print("\n测试数据集配置文件...")
    all_exist = True
    
    for dataset in datasets:
        if os.path.exists(dataset):
            print(f"✅ {dataset} 存在")
        else:
            print(f"❌ {dataset} 不存在")
            all_exist = False
    
    return all_exist

def test_base_model():
    """测试基础模型是否存在"""
    base_models = [
        'base_model/yolo11n.pt',
        'base_model/yolo11s.pt',
        'base_model/yolo11m.pt',
        'base_model/yolo11l.pt',
        'base_model/yolo11x.pt'
    ]
    
    print("\n测试基础模型...")
    found_models = []
    
    for model in base_models:
        if os.path.exists(model):
            print(f"✅ {model} 存在")
            found_models.append(model)
        else:
            print(f"⚠️  {model} 不存在")
    
    if found_models:
        print(f"\n找到 {len(found_models)} 个基础模型")
        return True
    else:
        print("\n❌ 未找到任何基础模型")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("YOLOv11 训练脚本测试")
    print("=" * 50)
    
    # 切换到train目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # 测试各项内容
    script_test = test_script_exists()
    dataset_test = test_dataset_config()
    model_test = test_base_model()
    
    print("\n" + "=" * 50)
    print("测试结果汇总")
    print("=" * 50)
    
    if script_test:
        print("✅ 训练脚本测试通过")
    else:
        print("❌ 训练脚本测试失败")
    
    if dataset_test:
        print("✅ 数据集配置测试通过")
    else:
        print("❌ 数据集配置测试失败")
    
    if model_test:
        print("✅ 基础模型测试通过")
    else:
        print("❌ 基础模型测试失败")
    
    if script_test and dataset_test and model_test:
        print("\n🎉 所有测试通过！训练环境已准备就绪。")
        print("\n接下来您可以：")
        print("1. 运行 start_train.bat 开始训练")
        print("2. 或使用命令行:")
        print("   python train_hat.py    # 训练安全帽检测模型")
        print("   python train_fall.py   # 训练倒地检测模型")
        print("   python train_fire.py   # 训练烟火检测模型")
        print("   python train_people.py # 训练区域入侵检测模型")
        print("   python train_all.py    # 训练所有模型")
        return True
    else:
        print("\n⚠️  部分测试失败，请检查上述错误信息。")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
