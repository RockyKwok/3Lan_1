#!/bin/bash

echo "========================================"
echo "Flask 代理服务器启动脚本"
echo "========================================"
echo ""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORK_DIR="${COZE_WORKSPACE_PATH:-$(dirname "$SCRIPT_DIR")}"
cd "$WORK_DIR"

# 检查 Python 是否可用
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo "错误：未找到 Python"
    echo "请先安装 Python 3"
    exit 1
fi

# 确定 Python 命令
PYTHON_CMD="python3"
if ! command -v python3 &> /dev/null; then
    PYTHON_CMD="python"
fi

# 检查并安装依赖
echo "检查依赖..."
$PYTHON_CMD -c "import flask, flask_cors, requests" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "安装 Flask 依赖..."
    $PYTHON_CMD -m pip install flask flask-cors requests -q
    if [ $? -ne 0 ]; then
        echo "错误：无法安装依赖"
        exit 1
    fi
fi
echo "✓ 依赖检查完成"
echo ""

# 检查后端服务是否运行
echo "检查后端服务..."
if curl -s http://localhost:5000/health > /dev/null 2>&1; then
    echo "✓ 后端服务运行正常"
else
    echo ""
    echo "⚠️  警告：后端服务未运行"
    echo ""
    echo "请先在另一个终端启动后端服务："
    echo "  cd $WORK_DIR"
    echo "  bash scripts/local_run.sh -m http"
    echo ""
    read -p "是否继续启动前端服务？(y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "已取消"
        exit 0
    fi
fi

echo ""
echo "启动 Flask 代理服务器..."
echo ""

# 启动代理服务器
$PYTHON_CMD scripts/flask_proxy_server.py 8000
