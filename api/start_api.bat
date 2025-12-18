@echo off
REM 关闭命令回显，使批处理文件运行时不会显示具体执行的命令

REM 切换到当前批处理文件所在的目录
cd /d "%~dp0"

call conda activate bishe
REM 运行API主程序
python app\main.py

REM 暂停，防止窗口立即关闭，方便查看运行结果
pause
