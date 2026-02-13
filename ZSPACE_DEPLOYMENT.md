# 极空间（ZSPACE）部署指南

## ✅ 极空间支持部署吗？

**答案：完全可以！** ⭐⭐⭐⭐⭐

极空间 NAS 基于 Linux 系统，完美支持 Docker 部署。

---

## 🏢 极空间 NAS 特性

| 特性 | 说明 | 部署支持 |
|------|------|---------|
| 操作系统 | 基于 Linux | ✅ 完全支持 |
| Docker 支持 | 内置 Docker | ✅ 完美支持 |
| SSH 访问 | 支持 | ✅ 完全支持 |
| 性能 | 通常不错 | ✅ 适合运行 |
| 存储 | 容量大 | ✅ 完全支持 |

---

## 🚀 部署方式

### 推荐方式：Docker 容器部署 ⭐⭐⭐⭐⭐

**最简单、最稳定、最推荐**

---

## 📋 详细部署步骤

### 步骤 1：确认极空间已开启 Docker

1. 打开极空间 App 或网页管理界面
2. 进入「应用中心」或「Docker」应用
3. 确认 Docker 已安装并运行

**如果未安装 Docker**：
- 在应用中心搜索 "Docker"
- 点击安装
- 等待安装完成

---

### 步骤 2：准备文件

#### 在您的电脑上操作：

**方式 A：通过文件管理器上传**

1. 找到翻译系统的所有文件
2. 打开极空间文件管理器（App 或网页）
3. 创建一个文件夹：`/Docker/translator`
4. 把所有文件上传到这个文件夹

**方式 B：通过 SSH 上传（推荐）**

```bash
# 1. 获取极空间 IP 地址
# 在极空间 App 中查看：设置 → 网络信息

# 2. 在您的电脑上打包项目
tar -czf translator.tar.gz /path/to/translator/

# 3. 上传到极空间
scp translator.tar.gz admin@极空间IP:/volume1/Docker/

# 4. SSH 连接到极空间
ssh admin@极空间IP

# 5. 解压文件
cd /volume1/Docker
mkdir -p translator
cd translator
tar -xzf ../translator.tar.gz
```

---

### 步骤 3：创建 Dockerfile

SSH 连接到极空间后，在项目目录创建 `Dockerfile`：

```bash
# 进入项目目录
cd /volume1/Docker/translator

# 创建 Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 安装 Python 依赖
RUN pip install --no-cache-dir \
    flask \
    flask-cors \
    requests \
    langgraph \
    langchain \
    langchain-openai \
    langgraph-checkpoint \
    psycopg \
    psycopg-pool \
    fastapi \
    uvicorn \
    && pip cache purge

# 复制代码
COPY . /app

# 创建日志目录
RUN mkdir -p /app/logs

# 暴露端口
EXPOSE 5000

# 设置环境变量
ENV PYTHONUNBUFFERED=1

# 启动服务
CMD ["python", "src/main.py", "-m", "http", "-p", "5000"]
EOF
```

---

### 步骤 4：创建 docker-compose.yml

在项目目录创建 `docker-compose.yml`：

```bash
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  translator:
    build: .
    container_name: zspace-translator
    ports:
      - "5000:5000"
    restart: unless-stopped
    environment:
      - COZE_WORKSPACE_PATH=/app
      - TZ=Asia/Shanghai
    volumes:
      - ./config:/app/config
      - ./assets:/app/assets
      - ./logs:/app/logs
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
EOF
```

---

### 步骤 5：构建 Docker 镜像

```bash
# 在项目目录执行
cd /volume1/Docker/translator

# 构建镜像（首次需要 5-10 分钟）
docker-compose build

# 查看镜像
docker images | grep translator
```

---

### 步骤 6：启动服务

```bash
# 启动容器
docker-compose up -d

# 查看容器状态
docker-compose ps

# 查看日志
docker-compose logs -f translator
```

---

### 步骤 7：访问服务

**方式 A：内网访问**
```
http://极空间IP:5000
```

**方式 B：通过极空间应用**
1. 打开极空间 App
2. 在「Docker」应用中找到 translator 容器
3. 点击打开访问

---

### 步骤 8：测试服务

```bash
# 测试健康检查
curl http://localhost:5000/health

# 测试翻译
curl -X POST http://localhost:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{"role": "user", "content": "翻译：你好"}],
    "stream": false,
    "session_id": "test"
  }'
```

---

## 🔧 极空间管理

### 通过 SSH 管理

```bash
# 连接到极空间
ssh admin@极空间IP

# 查看容器状态
cd /volume1/Docker/translator
docker-compose ps

# 查看日志
docker-compose logs -f translator

# 停止服务
docker-compose stop

# 启动服务
docker-compose start

# 重启服务
docker-compose restart

# 更新服务（修改代码后）
docker-compose down
docker-compose build
docker-compose up -d
```

### 通过极空间 Docker 应用管理

1. 打开极空间 App
2. 进入「Docker」应用
3. 找到 `zspace-translator` 容器
4. 可以查看日志、重启、停止等操作

---

## 📱 使用方法

### 方式 1：命令行翻译

SSH 连接到极空间：

```bash
ssh admin@极空间IP
cd /volume1/Docker/translator

# 运行翻译工具
docker exec -it zspace-translator python scripts/translate_cli.py
```

### 方式 2：Web 界面

打开浏览器访问：
```
http://极空间IP:5000/assets/translator_proxy.html
```

### 方式 3：家庭网络内使用

家里任何设备都可以访问：
- 电脑：`http://极空间IP:5000`
- 手机：`http://极空间IP:5000`
- 平板：`http://极空间IP:5000`

---

## 🌐 外网访问（可选）

### 方式 A：极空间自带外网访问

1. 在极空间 App 中启用外网访问
2. 获取外网地址
3. 访问：`http://外网地址:5000`

### 方式 B：端口转发

1. 在路由器设置端口转发
2. 外部端口 5000 转发到极空间 IP 的 5000
3. 访问：`http://公网IP:5000`

### 方式 C：VPN

1. 在极空间配置 VPN 服务
2. 通过 VPN 连接回家
3. 访问：`http://极空间内网IP:5000`

---

## 🔍 故障排查

### 问题 1：容器启动失败

```bash
# 查看详细日志
docker-compose logs translator

# 常见原因：
# - 端口 5000 被占用：修改 docker-compose.yml 中的端口
# - 内存不足：检查极空间内存使用情况
```

### 问题 2：无法访问服务

```bash
# 检查容器是否运行
docker-compose ps

# 检查端口是否开放
netstat -tuln | grep 5000

# 检查防火墙
# 极空间通常不需要额外配置
```

### 问题 3：翻译失败

```bash
# 查看日志
docker-compose logs -f translator

# 检查 API 配置
# 需要确保 COZE_WORKLOAD_IDENTITY_API_KEY 环境变量已配置
```

---

## 📊 资源占用

| 资源 | 占用量 | 说明 |
|------|-------|------|
| 内存 | 200-300MB | 轻微占用 |
| CPU | 5-10% | 闲置时几乎为 0 |
| 存储 | ~500MB | 代码和日志 |
| 网络 | 仅翻译时 | 平时不占用 |

---

## ✅ 极空间部署的优势

| 优势 | 说明 |
|------|------|
| ✅ **7x24运行** | 极空间一直开机，随时可用 |
| ✅ **全家共享** | 家里所有设备都能用 |
| ✅ **数据隐私** | 翻译内容在极空间本地 |
| ✅ **不占电脑** | 不需要个人电脑安装 |
| ✅ **管理简单** | 通过极空间 App 管理 |
| ✅ **性能稳定** | 极空间性能通常不错 |
| ✅ **省电** | 比一直开电脑省电 |

---

## 🎯 推荐配置

| 极空间型号 | 最低要求 | 推荐配置 |
|-----------|---------|---------|
| 极空间 Z2 | 2GB 内存 | 4GB 内存 |
| 极空间 Z2 Pro | 4GB 内存 | 8GB 内存 |
| 极空间 Z4 | 4GB 内存 | 8GB+ 内存 |
| 极空间 Z4 Pro | 8GB 内存 | 16GB 内存 |

---

## 🔄 自动启动

### 开机自动启动

docker-compose 已配置 `restart: unless-stopped`，极空间重启后会自动启动容器。

### 定时重启（可选）

```bash
# 编辑 crontab
crontab -e

# 添加定时重启（每天凌晨 3 点）
0 3 * * * cd /volume1/Docker/translator && docker-compose restart > /dev/null 2>&1
```

---

## 📝 维护建议

### 定期更新

```bash
# 1. 更新代码（如果有新版本）
# 重新上传文件到 /volume1/Docker/translator

# 2. 重新构建
docker-compose down
docker-compose build
docker-compose up -d

# 3. 验证
docker-compose ps
docker-compose logs -f translator
```

### 备份

```bash
# 备份配置和数据
cd /volume1/Docker/translator
tar -czf translator-backup-$(date +%Y%m%d).tar.gz \
  config/ assets/ logs/

# 备份到其他位置
cp translator-backup-*.tar.gz /volume1/Backup/
```

### 清理日志

```bash
# 清理旧日志（保留最近 7 天）
find /volume1/Docker/translator/logs -name "*.log" -mtime +7 -delete

# 或者使用 logrotate 配置自动清理
```

---

## 🎉 部署完成检查清单

- [ ] Docker 已安装并运行
- [ ] 文件已上传到 `/volume1/Docker/translator`
- [ ] Dockerfile 已创建
- [ ] docker-compose.yml 已创建
- [ ] 镜像构建成功
- [ ] 容器启动成功
- [ ] 健康检查通过
- [ ] 翻译功能测试通过
- [ ] 可以从内网访问
- [ ] 可以通过极空间 App 管理

---

## 📞 需要帮助？

### 常见问题

**Q1：极空间找不到 Docker？**
A: 在应用中心搜索并安装 Docker 应用

**Q2：如何获取极空间 IP？**
A: 在极空间 App 的设置 → 网络信息中查看

**Q3：SSH 密码是什么？**
A: 默认是您设置的极空间管理员密码

**Q4：如何配置外网访问？**
A: 使用极空间自带的外网访问功能或配置端口转发

**Q5：翻译服务占用资源大吗？**
A: 不大，内存约 200-300MB，闲置时几乎不占用 CPU

---

## 🚀 总结

### 极空间部署完全可行！

- ✅ **支持度**：100% 支持
- ✅ **难度**：⭐⭐ 简单
- ✅ **稳定性**：⭐⭐⭐⭐⭐ 非常稳定
- ✅ **推荐度**：⭐⭐⭐⭐⭐ 强烈推荐

### 推荐流程

1. 上传代码到极空间
2. 创建 Dockerfile 和 docker-compose.yml
3. 运行 `docker-compose up -d`
4. 访问 `http://极空间IP:5000`
5. 开始使用！

---

**极空间部署简单、稳定、方便，强烈推荐！** 🎉
