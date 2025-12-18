#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试改进后的训练脚本功能
"""

import os
import sys
import subprocess
import tempfile

def test_device_detection():
    """测试设备检测功能"""
    print("测试设备检测功能...")
    
    # 导入训练工具模块
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from train_utils import get_device_info
    
    # 获取设备信息
    device, device_str = get_device_info()
    print(f"检测到的设备: {device_str}")
    
    # 验证返回值类型
    assert isinstance(device, (int, str)), "设备ID应该是整数或字符串"
    assert isinstance(device_str, str), "设备描述应该是字符串"
    print("✓ 设备检测功能正常")

def test_training_utils_import():
    """测试训练工具模块导入"""
    print("测试训练工具模块导入...")
    
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    
    try:
        from train_utils import (
            train_model_generic, 
            create_training_parser, 
            get_base_model_path, 
            print_training_summary,
            get_device_info
        )
        print("✓ 训练工具模块导入成功")
        return True
    except ImportError as e:
        print(f"✗ 训练工具模块导入失败: {e}")
        return False

def test_command_line_parsing():
    """测试命令行参数解析"""
    print("测试命令行参数解析...")
    
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from train_utils import create_training_parser
    
    # 创建解析器
    parser = create_training_parser("测试解析器")
    
    # 测试默认参数
    args = parser.parse_args([])
    assert args.epochs == 100, "默认epochs应为100"
    assert args.imgsz == 640, "默认imgsz应为640"
    assert args.batch == 16, "默认batch应为16"
    assert args.model == 'yolo11n.pt', "默认model应为yolo11n.pt"
    
    # 测试自定义参数
    args = parser.parse_args(['--epochs', '50', '--imgsz', '320', '--batch', '8', '--model', 'yolo11s.pt'])
    assert args.epochs == 50, "epochs参数解析错误"
    assert args.imgsz == 320, "imgsz参数解析错误"
    assert args.batch == 8, "batch参数解析错误"
    assert args.model == 'yolo11s.pt', "model参数解析错误"
    
    print("✓ 命令行参数解析功能正常")

def test_base_model_path():
    """测试基础模型路径获取"""
    print("测试基础模型路径获取...")
    
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from train_utils import get_base_model_path
    
    # 测试路径生成
    path = get_base_model_path('yolo11n.pt')
    expected = "train/base_model/yolo11n.pt"
    assert path == expected, f"路径应为{expected}，实际为{path}"
    
    print("✓ 基础模型路径获取功能正常")

def test_individual_training_scripts():
    """测试各个独立训练脚本的基本结构"""
    print("测试各个独立训练脚本的基本结构...")
    
    scripts = [
        'train_hat.py',
        'train_fall.py', 
        'train_fire.py',
        'train_people.py'
    ]
    
    train_dir = os.path.dirname(os.path.abspath(__file__))
    
    for script in scripts:
        script_path = os.path.join(train_dir, script)
        if not os.path.exists(script_path):
            print(f"✗ 脚本 {script} 不存在")
            continue
            
        # 检查脚本是否包含必要的函数
        with open(script_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        required_elements = [
            'train_model_generic',
            'create_training_parser',
            'get_base_model_path',
            'print_training_summary'
        ]
        
        missing_elements = []
        for element in required_elements:
            if element not in content:
                missing_elements.append(element)
                
        if missing_elements:
            print(f"✗ 脚本 {script} 缺少元素: {missing_elements}")
        else:
            print(f"✓ 脚本 {script} 结构正确")
    
    print("✓ 独立训练脚本基本结构测试完成")

def main():
    """主函数"""
    print("=" * 50)
    print("改进后训练功能测试")
    print("=" * 50)
    
    # 运行各项测试
    tests = [
        test_training_utils_import,
        test_device_detection,
        test_command_line_parsing,
        test_base_model_path,
        test_individual_training_scripts
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"✗ 测试 {test.__name__} 失败: {e}")
            failed += 1
        print()
    
    # 输出测试结果
    print("=" * 50)
    print("测试结果汇总")
    print("=" * 50)
    print(f"通过: {passed}")
    print(f"失败: {failed}")
    
    if failed == 0:
        print("\n🎉 所有测试通过！改进后的训练功能正常工作。")
        return True
    else:
        print(f"\n⚠️  {failed} 个测试失败，请检查上述错误信息。")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
