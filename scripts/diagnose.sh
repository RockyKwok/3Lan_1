#!/bin/bash

echo "========================================"
echo "翻译系统诊断工具"
echo "========================================"
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查函数
check_service() {
    echo -n "1. 检查后端服务是否运行..."
    if curl -s http://localhost:5000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✓ 正常${NC}"
        return 0
    else
        echo -e "${RED}✗ 未运行${NC}"
        echo -e "${YELLOW}提示: 请运行 'bash scripts/local_run.sh -m http' 启动服务${NC}"
        return 1
    fi
}

check_api() {
    echo -n "2. 检查翻译 API 是否可用..."
    response=$(curl -s -X POST http://localhost:5000/v1/chat/completions \
        -H "Content-Type: application/json" \
        -d '{
            "messages": [{"role": "user", "content": "请将中文翻译成英文：你好"}],
            "stream": false,
            "session_id": "diagnostic-test"
        }' 2>&1)

    if echo "$response" | grep -q '"choices"'; then
        echo -e "${GREEN}✓ 正常${NC}"
        echo ""
        echo "测试翻译结果："
        echo "$response" | grep -o '"content":"[^"]*"' | head -1 | sed 's/"content":"//;s/"$//' | sed 's/\\n/\n/g' | head -5
        echo ""
        return 0
    else
        echo -e "${RED}✗ 异常${NC}"
        echo "响应内容: $response"
        return 1
    fi
}

check_files() {
    echo -n "3. 检查前端文件是否存在..."
    if [ -f "assets/translator.html" ]; then
        echo -e "${GREEN}✓ 存在${NC}"
        return 0
    else
        echo -e "${RED}✗ 不存在${NC}"
        return 1
    fi
}

check_port() {
    echo -n "4. 检查端口 5000 是否被占用..."
    if lsof -Pi :5000 -sTCP:LISTEN -t >/dev/null 2>&1; then
        echo -e "${GREEN}✓ 已被服务占用${NC}"
        return 0
    else
        echo -e "${RED}✗ 端口空闲${NC}"
        return 1
    fi
}

print_usage() {
    echo ""
    echo "========================================"
    echo "使用说明"
    echo "========================================"
    echo ""
    echo "步骤1: 启动后端服务"
    echo "  cd /workspace/projects"
    echo "  bash scripts/local_run.sh -m http"
    echo ""
    echo "步骤2: 启动前端服务器（新终端）"
    echo "  cd /workspace/projects"
    echo "  python -m http.server 8000"
    echo ""
    echo "步骤3: 打开浏览器访问"
    echo "  http://localhost:8000/assets/translator.html"
    echo ""
    echo "或者直接打开测试页面："
    echo "  http://localhost:8000/assets/test.html"
    echo ""
}

# 执行检查
check_port
check_files

if check_service; then
    if check_api; then
        echo -e "${GREEN}========================================${NC}"
        echo -e "${GREEN}✓ 所有检查通过！系统运行正常${NC}"
        echo -e "${GREEN}========================================${NC}"
        print_usage
        exit 0
    else
        echo ""
        echo -e "${YELLOW}注意: API 检查失败，请查看上方错误信息${NC}"
        exit 1
    fi
else
    echo ""
    echo -e "${YELLOW}请先启动后端服务后再次运行此脚本${NC}"
    print_usage
    exit 1
fi
