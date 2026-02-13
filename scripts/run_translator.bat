@echo off
chcp 65001 >nul
echo ========================================
echo 命令行翻译工具 (Windows 版)
echo ========================================
echo.

REM 检查 Python 是否可用
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到 Python
    echo 请先安装 Python 3
    pause
    exit /b 1
)

echo 正在启动翻译工具...
echo.

python scripts\translate_cli.py

echo.
echo 按任意键退出...
pause >nul
