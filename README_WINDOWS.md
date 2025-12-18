# YOLOv11 Windows 版本

这个项目是基于 YOLOv11 的安全检测系统，经过修改后可在 Windows 系统上运行，原版本是为 Jetson Nano 设计的。

## 项目架构

```
yolov11-windows/
├── 检测核心模块
│   ├── fall_windows.py      # 人员倒地检测核心类
│   ├── fire_windows.py      # 烟火检测核心类
│   ├── hat_windows.py       # 安全帽检测核心类
│   └── people_windows.py    # 区域入侵检测核心类
├── 用户界面
│   ├── main_gui.py          # 主图形界面程序
│   └── start_project.bat    # Windows启动脚本
├── 独立运行脚本
│   ├── run_fall_windows.py  # 独立运行倒地检测
│   ├── run_fire_windows.py  # 独立运行烟火检测
│   ├── run_hat_windows.py   # 独立运行安全帽检测
│   └── run_people_windows.py# 独立运行区域入侵检测
├── 模型文件
│   └── model/
│       ├── fall.pt          # 人员倒地检测模型
│       ├── fire.pt          # 烟火检测模型
│       ├── hat.pt           # 安全帽检测模型
│       └── people.pt        # 区域入侵检测模型
├── 测试和文档
│   ├── README_WINDOWS.md    # Windows版本说明文档
│   ├── test_windows_version.py  # 项目完整性测试脚本
│   └── test_single_function.py  # 单功能测试脚本
└── 数据集和训练
    ├── dataset/             # 训练数据集
    └── dataset1/            # 备用数据集
```

## 功能特性

- 人员倒地检测
- 烟火检测
- 安全帽检测
- 区域入侵检测

## 环境要求

- Windows 10 或更高版本
- Python 3.7 或更高版本
- CUDA 兼容的 NVIDIA 显卡（可选，用于 GPU 加速）

## 安装步骤

1. 克隆或下载此项目到本地

2. 安装必要的 Python 包：
   ```
   pip install ultralytics opencv-python pillow numpy tkinter
   ```

3. 如果需要 GPU 加速，请安装 CUDA 和 cuDNN，并安装对应的 PyTorch 版本：
   ```
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

## 运行方法

### 方法一：使用图形界面（推荐）

```
python main_gui.py
```

在图形界面中，您可以选择不同的检测功能：
- 人员倒地检测
- 烟火检测
- 安全帽检测
- 区域入侵检测

### 方法二：单独运行某个检测功能

```
python run_fall_windows.py     # 人员倒地检测
python run_fire_windows.py     # 烟火检测
python run_hat_windows.py      # 安全帽检测
python run_people_windows.py   # 区域入侵检测
```

## 使用说明

1. 运行程序后，系统会自动打开摄像头进行实时检测
2. 按 'q' 键可以退出程序
3. 在 GUI 界面中，点击"启动检测"按钮开始检测，点击"停止检测"按钮停止检测

## 模型文件

项目中已经包含了预训练的模型文件：
- `model/fall.pt` - 人员倒地检测模型
- `model/fire.pt` - 烟火检测模型
- `model/hat.pt` - 安全帽检测模型
- `model/people.pt` - 区域入侵检测模型

## 注意事项

1. 确保您的计算机有可用的摄像头
2. 如果没有摄像头，可以修改代码使用视频文件作为输入源
3. GPU 加速可以显著提高检测速度，但 CPU 也可以正常运行
4. 如果遇到 CUDA 相关错误，请检查 CUDA 和 PyTorch 的版本兼容性

## 性能优化建议

1. 调整检测置信度阈值以平衡准确性和速度
2. 使用更高性能的 GPU 可以提高帧率
3. 在光线充足的环境下检测效果更好

## 模型训练

本项目支持自定义模型训练，您可以使用自己的数据集训练新的模型。

### 训练准备

1. 确保已下载训练数据集到对应的目录：
   ```
   train/
   ├── dataset_fall/      # 倒地检测数据集
   ├── dataset_fire/      # 烟火检测数据集
   ├── dataset_hat/       # 安全帽检测数据集
   └── dataset_people/    # 区域入侵检测数据集
   ```

2. 确保基础模型文件存在于 `train/base_model/` 目录中：
   - yolo11n.pt (默认使用)
   - yolo11s.pt
   - yolo11m.pt
   - yolo11l.pt
   - yolo11x.pt

### 训练方法

#### 方法一：使用图形化训练脚本（推荐）
```
cd train
start_train.bat
```

在交互式菜单中选择要训练的模型类型。

#### 方法二：使用命令行训练单个模型
```
cd train

# 训练特定检测模型
python train_hat.py     # 安全帽检测
python train_fall.py    # 倒地检测
python train_fire.py    # 烟火检测
python train_people.py  # 区域入侵检测
```

#### 方法三：使用命令行训练所有模型
```
cd train
python train_all.py [--model hat|fall|fire|people|all]
```

### 训练参数

所有训练脚本都使用以下默认参数：
- **epochs**: 100（训练轮数）
- **imgsz**: 640（图像尺寸）
- **batch**: 16（批次大小）
- **基础模型**: YOLOv11n（可在脚本中修改为其他版本）

### 训练输出

训练完成后，模型将保存在以下目录：
```
train/output_model/
├── hat_detection/      # 安全帽检测模型输出
├── fall_detection/     # 倒地检测模型输出
├── fire_detection/     # 烟火检测模型输出
└── people_detection/   # 区域入侵检测模型输出
```

每个模型目录下都有 `weights/` 子目录，其中包含：
- `best.pt`: 最佳权重文件
- `last.pt`: 最后一轮权重文件

### 训练完成后的模型使用

训练完成后，将最佳权重文件复制到`model/`目录以替换原有模型：

```bash
# Windows
copy train\output_model\hat_detection\weights\best.pt model\hat.pt
copy train\output_model\fall_detection\weights\best.pt model\fall.pt
copy train\output_model\fire_detection\weights\best.pt model\fire.pt
copy train\output_model\people_detection\weights\best.pt model\people.pt
```

### 更多训练说明

详细训练指南请参考 [TRAINING_INSTRUCTIONS.md](train/TRAINING_INSTRUCTIONS.md) 文件。
