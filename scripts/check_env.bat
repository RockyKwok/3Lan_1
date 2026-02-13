@echo off
chcp 65001 >nul
echo ========================================
echo Windows 环境检查工具
echo ========================================
echo.

REM 检查 Python
echo [1/5] 检查 Python...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    python --version
    echo ✓ Python 已安装
) else (
    py --version >nul 2>&1
    if %errorlevel% equ 0 (
        py --version
        echo ✓ Python 已安装（使用 py 命令）
    ) else (
        echo ✗ 未找到 Python
        echo 请安装 Python 3: https://www.python.org/downloads/
        pause
        exit /b 1
    )
)
echo.

REM 检查项目目录
echo [2/5] 检查项目目录...
if exist "scripts\translate_cli.py" (
    echo ✓ 项目目录存在
) else (
    echo ✗ 项目目录不存在
    echo 请确认当前目录正确
    pause
    exit /b 1
)
echo.

REM 检查后端服务
echo [3/5] 检查后端服务...
curl -s http://localhost:5000/health >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ 后端服务运行正常
) else (
    echo ⚠ 后端服务未运行
    echo 请先运行: python src\main.py -m http
)
echo.

REM 检查必要模块
echo [4/5] 检查 Python 模块...
python -c "import sys, json, requests" >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ 必要模块已安装
) else (
    echo ⚠ 部分模块未安装
    echo 运行: python -m pip install requests
)
echo.

REM 测试网络连接
echo [5/5] 测试网络连接...
ping -n 1 localhost >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ 网络连接正常
) else (
    echo ⚠ 网络连接异常
)
echo.

echo ========================================
echo 检查完成
echo ========================================
echo.
echo 如果所有检查都通过，您可以运行翻译工具：
echo.
echo 方式 1（双击）: scripts\run_translator.bat
echo 方式 2（命令）: python scripts\translate_cli.py
echo.
pause
