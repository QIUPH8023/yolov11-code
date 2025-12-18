#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一训练管理脚本
支持训练所有检测模型或指定模型
"""

import os
import sys
import argparse
import subprocess

def train_model(model_type):
    """训练指定类型的模型，并实时显示训练过程"""
    script_map = {
        'hat': 'train_hat.py',
        'fall': 'train_fall.py',
        'fire': 'train_fire.py',
        'people': 'train_people.py'
    }
    
    if model_type not in script_map:
        print(f"错误: 不支持的模型类型 '{model_type}'")
        return False
    
    script_name = script_map[model_type]
    script_path = os.path.join(os.path.dirname(__file__), script_name)
    
    if not os.path.exists(script_path):
        print(f"错误: 找不到训练脚本 {script_path}")
        return False
    
    print(f"开始训练 {model_type} 检测模型...")
    print(f"执行脚本: {script_path}")
    print("-" * 50)
    
    try:
        # 执行训练脚本，实时显示输出
        process = subprocess.Popen(
            [sys.executable, script_path],
            cwd=os.path.dirname(script_path),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1,
            encoding='utf-8',
            errors='ignore'  # 忽略编码错误
        )
        
        # 实时读取并打印输出
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                print(output.strip())
        
        # 获取返回码
        return_code = process.poll()
        
        if return_code == 0:
            print(f"✅ {model_type} 模型训练成功!")
            return True
        else:
            print(f"❌ {model_type} 模型训练失败! 返回码: {return_code}")
            return False
            
    except Exception as e:
        print(f"执行训练脚本时出现错误: {e}")
        return False

def train_all_models():
    """训练所有模型"""
    models = ['hat', 'fall', 'fire', 'people']
    results = {}
    
    print("=" * 50)
    print("开始训练所有检测模型")
    print("=" * 50)
    
    for model in models:
        print(f"\n{'-' * 30}")
        print(f"训练 {model} 检测模型")
        print(f"{'-' * 30}")
        
        success = train_model(model)
        results[model] = success
    
    # 输出汇总结果
    print("\n" + "=" * 50)
    print("训练结果汇总")
    print("=" * 50)
    
    for model, success in results.items():
        status = "✅ 成功" if success else "❌ 失败"
        print(f"{model:8}: {status}")
    
    all_success = all(results.values())
    if all_success:
        print("\n🎉 所有模型训练完成!")
        print("\n要使用新训练的模型，请执行以下命令:")
        print("  cp train/output_model/hat_detection/weights/best.pt model/hat.pt")
        print("  cp train/output_model/fall_detection/weights/best.pt model/fall.pt")
        print("  cp train/output_model/fire_detection/weights/best.pt model/fire.pt")
        print("  cp train/output_model/people_detection/weights/best.pt model/people.pt")
    else:
        print("\n⚠️  部分模型训练失败，请检查错误信息")
        sys.exit(1)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='YOLOv11 模型训练管理工具')
    parser.add_argument('--model', choices=['hat', 'fall', 'fire', 'people', 'all'], 
                       default='all', help='要训练的模型类型')
    
    args = parser.parse_args()
    
    if args.model == 'all':
        train_all_models()
    else:
        success = train_model(args.model)
        if not success:
            sys.exit(1)

if __name__ == "__main__":
    main()
