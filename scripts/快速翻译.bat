@echo off
chcp 65001 >nul
title 多语言翻译工具
echo.
echo ========================================
echo     多语言翻译工具
echo ========================================
echo.
echo 正在启动...
echo.

python scripts\translate_cli.py

if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo 启动失败
    echo ========================================
    echo.
    echo 可能的原因：
    echo 1. 后端服务未启动
    echo 2. Python 未安装或未配置
    echo.
    echo 解决方法：
    echo 1. 启动后端: 双击 start_backend.bat
    echo 2. 检查环境: 双击 check_env.bat
    echo.
)

pause
