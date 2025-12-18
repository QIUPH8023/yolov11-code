# YOLOv11 模型训练说明

## 目录结构

```
train/
├── base_model/              # 基础预训练模型
├── dataset_fall/            # 倒地检测数据集
├── dataset_fire/            # 烟火检测数据集
├── dataset_hat/             # 安全帽检测数据集
├── dataset_people/          # 区域入侵检测数据集
├── output_model/            # 训练输出模型
├── train_hat.py             # 安全帽检测训练脚本
├── train_fall.py            # 倒地检测训练脚本
├── train_fire.py            # 烟火检测训练脚本
├── train_people.py          # 区域入侵检测训练脚本
├── train_all.py             # 统一训练管理脚本
├── start_train.bat          # Windows训练启动脚本
└── TRAINING_INSTRUCTIONS.md # 本说明文档
```

## 训练方式

### 1. 使用命令行训练

```bash
# 训练单个模型
python train/train_hat.py     # 安全帽检测
python train/train_fall.py    # 倒地检测
python train/train_fire.py    # 烟火检测
python train/train_people.py  # 区域入侵检测

# 训练所有模型
python train/train_all.py

# 训练指定模型
python train/train_all.py --model hat
```

### 2. 使用批处理脚本训练（Windows）

双击运行 `train/start_train.bat`，根据提示选择要训练的模型。

## 训练参数说明

所有训练脚本都支持以下命令行参数：

- **--epochs**: 训练轮数（默认100）
- **--imgsz**: 图像尺寸（默认640）
- **--batch**: 批次大小（默认16）
- **--model**: 基础模型（默认yolo11n.pt，可选yolo11s.pt、yolo11m.pt、yolo11l.pt、yolo11x.pt）

### 设备信息显示

训练开始时会自动显示使用的设备信息（CPU或GPU）。

## 训练输出

训练完成后，模型将保存在以下目录：

```
train/output_model/
├── hat_detection/           # 安全帽检测模型
├── fall_detection/          # 倒地检测模型
├── fire_detection/          # 烟火检测模型
└── people_detection/        # 区域入侵检测模型
```

每个模型目录下都有 `weights/` 子目录，其中包含：
- `best.pt`: 最佳权重文件
- `last.pt`: 最后一轮权重文件

## 使用新训练的模型

训练完成后，将最佳权重文件复制到 `model/` 目录以替换原有模型：

```bash
# Linux/Mac
cp train/output_model/hat_detection/weights/best.pt model/hat.pt
cp train/output_model/fall_detection/weights/best.pt model/fall.pt
cp train/output_model/fire_detection/weights/best.pt model/fire.pt
cp train/output_model/people_detection/weights/best.pt model/people.pt

# Windows
copy train\output_model\hat_detection\weights\best.pt model\hat.pt
copy train\output_model\fall_detection\weights\best.pt model\fall.pt
copy train\output_model\fire_detection\weights\best.pt model\fire.pt
copy train\output_model\people_detection\weights\best.pt model\people.pt
```

## 自定义训练参数

如需修改训练参数，可直接编辑对应的训练脚本：

```python
# 在 train_hat.py 中修改以下参数
results = model.train(
    data=data_yaml,
    epochs=100,           # 训练轮数
    imgsz=640,            # 图像尺寸
    batch=16,             # 批次大小
    name="hat_detection", # 实验名称
    project="train/output_model",  # 输出目录
)
```

## 注意事项

1. 确保已安装必要的依赖：
   ```bash
   pip install ultralytics
   ```

2. 训练过程可能需要较长时间，具体取决于：
   - 数据集大小
   - 训练参数设置
   - 硬件性能（推荐使用GPU）

3. 训练过程中会显示进度信息和评估指标

4. 如遇到内存不足问题，可适当减小 `batch` 参数值

## 故障排除

### 1. 依赖问题
如果出现模块导入错误，请确保已安装所有必要依赖：
```bash
pip install ultralytics torch torchvision
```

### 2. 内存不足
降低批次大小：
```python
batch=8  # 或更小
```

### 3. GPU相关问题
如果GPU不可用，脚本会自动切换到CPU训练，但速度会较慢。

### 4. 数据集问题
确保数据集目录结构正确且配置文件存在：
- `train/dataset_*/data.yaml`
- `train/dataset_*/train/images/`
- `train/dataset_*/train/labels/`
