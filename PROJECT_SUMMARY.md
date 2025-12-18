# YOLOv11 Windows版本项目总结

## 项目概述
本项目是将原本为Jetson Nano平台设计的YOLOv11目标检测系统移植到Windows平台的完整解决方案。项目包含四个主要功能模块：
1. 安全帽检测 (Hat Detection)
2. 区域入侵检测 (People Detection)
3. 烟火检测 (Fire Detection)
4. 倒地检测 (Fall Detection)

## 主要改动内容

### 1. 移除Jetson Nano特定依赖
- 移除了所有与Jetson Nano硬件相关的代码
- 删除了CSI摄像头相关配置
- 移除了GPIO控制相关代码

### 2. 视频输入适配
- 使用OpenCV的标准摄像头访问方式：`cv2.VideoCapture(0)`
- 添加了视频文件作为备选输入源
- 改进了摄像头连接失败时的错误处理机制

### 3. 视频输出功能增强
- 为每个检测模块添加了视频保存功能
- 实现了自动创建输出目录
- 使用MP4编码格式保证兼容性

### 4. 文件结构调整
- 创建了统一的模型存放目录 `model/`
- 创建了输出目录 `output/` 用于保存处理结果
- 创建了测试视频目录 `videos/`

## 各模块详细说明

### 安全帽检测 (Hat Detection)
- **入口文件**: `run_hat_windows.py`
- **核心模块**: `hat_windows.py`
- **模型文件**: `model/hat.pt`
- **输出文件**: `output/output_hat.mp4`

### 区域入侵检测 (People Detection)
- **入口文件**: `run_people_windows.py`
- **核心模块**: `people_windows.py`
- **模型文件**: `model/people.pt`
- **输出文件**: `output/output_people.mp4`
- **特色功能**: 中文提示、区域入侵检测

### 烟火检测 (Fire Detection)
- **入口文件**: `run_fire_windows.py`
- **核心模块**: `fire_windows.py`
- **模型文件**: `model/fire.pt`
- **输出文件**: `output/output_fire.mp4`

### 倒地检测 (Fall Detection)
- **入口文件**: `run_fall_windows.py`
- **核心模块**: `fall_windows.py`
- **模型文件**: `model/fall.pt`
- **输出文件**: `output/output_fall.mp4`

## 运行方法

### 单独运行各模块
```bash
# 安全帽检测
python run_hat_windows.py

# 区域入侵检测
python run_people_windows.py

# 烟火检测
python run_fire_windows.py

# 倒地检测
python run_fall_windows.py
```

### 一键运行所有模块
```bash
# Windows批处理文件
start_project.bat
```

### 图形界面运行
```bash
python main_gui.py
```

## 项目特点

1. **跨平台兼容性**: 完全适配Windows系统环境
2. **即开即用**: 不需要额外硬件，使用普通USB摄像头即可运行
3. **实时检测**: 支持实时视频流处理
4. **结果保存**: 自动保存检测结果到视频文件
5. **用户友好**: 提供图形界面和命令行两种操作方式
6. **错误处理**: 完善的异常处理机制，提高系统稳定性
7. **GPU加速**: 所有检测和训练任务优先使用GPU进行计算，提高处理速度

## 技术栈

- Python 3.x
- OpenCV-Python
- PyTorch
- Ultralytics YOLOv8
- Pillow (图像处理)
- Tkinter (GUI界面)

## 项目文件结构

```
├── model/                 # 模型文件目录
│   ├── fall.pt           # 倒地检测模型
│   ├── fire.pt           # 烟火检测模型
│   ├── hat.pt            # 安全帽检测模型
│   └── people.pt         # 区域入侵检测模型
├── output/                # 输出视频目录
│   ├── output_fall.mp4   # 倒地检测输出
│   ├── output_fire.mp4   # 烟火检测输出
│   ├── output_hat.mp4    # 安全帽检测输出
│   └── output_people.mp4 # 区域入侵检测输出
├── videos/                # 测试视频目录
│   ├── fall.mp4          # 倒地检测测试视频
│   ├── fire.mp4          # 烟火检测测试视频
│   ├── hat.mp4           # 安全帽检测测试视频
│   └── people.mp4        # 区域入侵检测测试视频
├── *.py                  # 各功能模块实现文件
├── main_gui.py           # 图形界面主程序
├── start_project.bat     # Windows批处理启动脚本
└── README_WINDOWS.md     # Windows平台使用说明
```

## 注意事项

1. 确保已安装所有必要的Python依赖包
2. 摄像头需要正确的驱动程序支持
3. 首次运行可能需要下载预训练模型
4. 输出视频会自动保存到output目录
5. 如需使用自定义视频，请替换videos目录下的对应文件

## 测试验证

所有模块均已通过测试验证：
- ✅ Hat Detection 正常运行并输出视频
- ✅ People Detection 正常运行并输出视频
- ✅ Fire Detection 正常运行并输出视频
- ✅ Fall Detection 正常运行并输出视频
- ✅ GUI界面可正常使用
- ✅ 批处理脚本能正确启动所有模块

该项目现已完全适配Windows平台，可直接部署使用。
