@echo off
chcp 65001 >nul
echo ========================================
echo 启动后端服务 (Windows 版)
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

echo 正在启动后端服务...
echo 服务将在 http://localhost:5000 运行
echo 按 Ctrl+C 停止服务
echo.

python src\main.py -m http
