@echo off
title YOLOv11 模型训练启动脚本

echo ========================================
echo   YOLOv11 模型训练启动脚本
echo ========================================
echo.

echo 请选择要训练的模型：
echo 1. 安全帽检测模型 (hat)
echo 2. 倒地检测模型 (fall)
echo 3. 烟火检测模型 (fire)
echo 4. 区域入侵检测模型 (people)
echo 5. 训练所有模型
echo 6. 查看训练说明
echo.
echo 输入对应数字并按回车：

set /p choice="请输入选择: "

cd /d %~dp0

if "%choice%"=="1" (
    echo 正在训练安全帽检测模型...
    python train_hat.py
) else if "%choice%"=="2" (
    echo 正在训练倒地检测模型...
    python train_fall.py
) else if "%choice%"=="3" (
    echo 正在训练烟火检测模型...
    python train_fire.py
) else if "%choice%"=="4" (
    echo 正在训练区域入侵检测模型...
    python train_people.py
) else if "%choice%"=="5" (
    echo 正在训练所有模型...
    python train_all.py
) else if "%choice%"=="6" (
    echo.
    echo 训练说明：
    echo ================================
    echo 1. 确保已安装必要的依赖：
    echo    pip install ultralytics
    echo.
    echo 2. 训练参数说明：
    echo    - epochs: 训练轮数（默认100）
    echo    - imgsz: 图像尺寸（默认640）
    echo    - batch: 批次大小（默认16）
    echo.
    echo 3. 训练输出：
    echo    模型将保存在 train/output_model/ 目录下
    echo.
    echo 4. 使用新模型：
    echo    训练完成后，将 best.pt 文件复制到 model/ 目录
    echo    以替换对应的检测模型
    echo.
    pause
    goto :eof
) else (
    echo 无效的选择，请重新运行脚本并输入正确的数字。
)

pause
