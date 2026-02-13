@echo off
chcp 65001 >nul
title Python 安装检查
echo.
echo ========================================
echo     检查 Python 是否已安装
echo ========================================
echo.

REM 检查 python 命令
echo [1] 检查 python 命令...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Python 已安装
    python --version
    goto :check_complete
)

REM 检查 py 命令（Windows Python 启动器）
echo [2] 检查 py 命令...
py --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Python 已安装（使用 py 启动器）
    py --version
    goto :check_complete
)

REM 都没找到
echo ✗ 未找到 Python
echo.
echo 您的电脑尚未安装 Python
echo.
goto :install_guide

:check_complete
echo.
echo ========================================
echo ✓ 恭喜！您的电脑已安装 Python
echo ========================================
echo.
echo 您可以继续使用翻译工具：
echo.
echo 方式 1（双击）: 双击 "快速翻译.bat"
echo 方式 2（命令）: python scripts\translate_cli.py
echo.
goto :end

:install_guide
echo ========================================
echo     如何安装 Python
echo ========================================
echo.
echo 安装步骤：
echo.
echo 步骤 1: 下载 Python
echo 访问官网：https://www.python.org/downloads/
echo.
echo 步骤 2: 安装 Python
echo 1. 点击下载 "Download Python 3.x.x"
echo 2. 运行下载的安装程序
echo 3. ★重要★ 勾选 "Add Python to PATH"
echo 4. 点击 "Install Now"
echo.
echo 步骤 3: 验证安装
echo 安装完成后，重新运行此脚本检查
echo.
echo 更多详细信息，请查看：WINDOWS_GUIDE.md
echo.

:end
pause
