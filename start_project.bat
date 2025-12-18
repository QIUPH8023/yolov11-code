@echo off
title YOLOv11 安全检测系统

echo ========================================
echo   YOLOv11 Windows 版本启动脚本
echo ========================================
echo.

echo 请选择要运行的模式：
echo 1. 图形界面模式 (推荐)
echo 2. 单独倒地检测模式
echo 3. 单独烟火检测模式
echo 4. 单独安全帽检测模式
echo 5. 单独区域入侵检测模式
echo 6. 查看说明文档
echo.
echo 输入对应数字并按回车：
call conda activate bishe

set /p choice="请输入选择: "

if "%choice%"=="1" (
    echo 正在启动图形界面模式...
    python main_gui.py
) else if "%choice%"=="2" (
    echo 正在启动单独倒地检测模式...
    python run_fall_windows.py
) else if "%choice%"=="3" (
    echo 正在启动单独烟火检测模式...
    python run_fire_windows.py
) else if "%choice%"=="4" (
    echo 正在启动单独安全帽检测模式...
    python run_hat_windows.py
) else if "%choice%"=="5" (
    echo 正在启动单独区域入侵检测模式...
    python run_people_windows.py
) else if "%choice%"=="6" (
    echo 正在打开说明文档...
    if exist "README_WINDOWS.md" (
        start "" "README_WINDOWS.md"
    ) else (
        echo 未找到说明文档 README_WINDOWS.md
    )
) else (
    echo 无效的选择，请重新运行脚本并输入正确的数字。
)

pause
