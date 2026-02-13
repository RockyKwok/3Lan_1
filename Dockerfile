FROM python:3.10-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 安装 Python 依赖（使用 pip，不使用 uv）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目文件
COPY . /app

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV COZE_WORKSPACE_PATH=/app

EXPOSE 5000

CMD ["python", "src/main.py", "-m", "http", "-p", "5000"]
