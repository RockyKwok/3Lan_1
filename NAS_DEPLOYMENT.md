# NAS 部署指南

## ✅ 可以在 NAS 上部署吗？

**答案：完全可以！** ⭐⭐⭐⭐⭐

大多数现代 NAS 都支持部署这个翻译系统。

---

## 🏠 支持的 NAS 品牌

| 品牌 | 是否支持 | 部署方式 |
|------|---------|---------|
| 群晖 Synology | ✅ 支持 | Docker / Python |
| 威联通 QNAP | ✅ 支持 | Docker / Python |
| 铁威马 TerraMaster | ✅ 支持 | Docker / Python |
| 华芸 ASUSTOR | ✅ 支持 | Docker / Python |
| 海康威视 Hikvision | ✅ 支持 | Docker |
| 其他 Linux NAS | ✅ 支持 | Docker / Python |

---

## 🚀 部署方式选择

### 方式 1：使用 Docker（推荐）⭐⭐⭐⭐⭐

**最简单、最稳定的方式**

#### 步骤：

1. **安装 Docker**
   - 群晖：套件中心 → 搜索 "Docker" → 安装
   - QNAP：App Center → 搜索 "Container Station" → 安装
   - 其他：在管理界面安装 Docker

2. **创建 Dockerfile**

   在 NAS 上创建文件 `Dockerfile`：
   ```dockerfile
   FROM python:3.10-slim

   # 安装依赖
   RUN pip install --no-cache-dir \
       flask \
       flask-cors \
       requests \
       langgraph \
       langchain \
       langchain-openai \
       psycopg \
       psycopg-pool \
       fastapi \
       uvicorn

   # 创建工作目录
   WORKDIR /app

   # 复制代码
   COPY . /app

   # 暴露端口
   EXPOSE 5000

   # 启动服务
   CMD ["python", "src/main.py", "-m", "http", "-p", "5000"]
   ```

3. **创建 docker-compose.yml**

   ```yaml
   version: '3.8'

   services:
     translator:
       build: .
       container_name: translator-service
       ports:
         - "5000:5000"
       restart: unless-stopped
       environment:
         - COZE_WORKSPACE_PATH=/app
       volumes:
         - ./data:/app/data
         - ./logs:/app/logs
   ```

4. **构建并运行**

   ```bash
   # SSH 连接到 NAS
   ssh admin@你的NAS地址

   # 进入项目目录
   cd /volume1/docker/translator

   # 构建镜像
   docker-compose build

   # 启动服务
   docker-compose up -d

   # 查看日志
   docker-compose logs -f
   ```

5. **访问服务**

   ```
   http://你的NAS地址:5000
   ```

#### 优点：
- ✅ 环境隔离，不影响 NAS 系统
- ✅ 管理简单，一键启动/停止
- ✅ 易于备份和迁移
- ✅ 资源占用少

---

### 方式 2：直接安装 Python

**适合有 Shell 访问权限的 NAS**

#### 步骤：

1. **启用 SSH**

   - 群晖：控制面板 → 终端机和 SNMP → 启用 SSH
   - QNAP：控制台 → 网络服务 → Telnet/SSH → 启用 SSH

2. **SSH 连接到 NAS**

   ```bash
   ssh admin@你的NAS地址
   ```

3. **安装 Python**

   **群晖**：
   ```bash
   # 通过套件中心安装 Python
   # 或使用 ipkg
   ipkg update
   ipkg install python3
   ```

   **QNAP**：
   ```bash
   # 通过 App Center 安装 Python
   # 或使用 Entware
   opkg update
   opkg install python3
   ```

4. **安装依赖**

   ```bash
   pip3 install flask flask-cors requests langgraph langchain
   ```

5. **上传代码**

   ```bash
   # 在本地打包
   tar -czf translator.tar.gz .

   # 上传到 NAS
   scp translator.tar.gz admin@你的NAS地址:/volume1/homes/admin/

   # 在 NAS 解压
   cd /volume1/homes/admin
   tar -xzf translator.tar.gz
   cd translator
   ```

6. **启动服务**

   ```bash
   # 启动后端
   python3 src/main.py -m http

   # 或者后台运行
   nohup python3 src/main.py -m http > translator.log 2>&1 &
   ```

7. **配置开机自启动**

   创建 `/etc/init.d/translator`：
   ```bash
   #!/bin/sh
   cd /volume1/translator
   python3 src/main.py -m http
   ```

   设置权限：
   ```bash
   chmod +x /etc/init.d/translator
   ln -s /etc/init.d/translator /usr/local/etc/rc.d/S99translator
   ```

#### 优点：
- ✅ 直接运行，性能好
- ✅ 资源占用少
- ✅ 不需要 Docker

#### 缺点：
- ❌ 环境配置较复杂
- ❌ 可能与 NAS 系统冲突

---

### 方式 3：使用 NAS 应用商店（如果可用）

**某些 NAS 平台有 Python 应用**

#### 群晖：
- 套件中心 → 搜索 "Python"
- 安装后，可以通过群晖的 Python 环境运行

#### QNAP：
- App Center → 搜索 "Python 3"
- 安装后，可以在 Container Station 中使用

---

## 📊 不同 NAS 品牌部署对比

| 品牌 | Docker | 直接 Python | 难度 | 推荐度 |
|------|--------|-----------|------|--------|
| 群晖 Synology | ✅ 支持 | ⚠️ 需配置 | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| QNAP | ✅ 支持 | ⚠️ 需配置 | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| TerraMaster | ✅ 支持 | ⚠️ 需配置 | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| ASUSTOR | ✅ 支持 | ⚠️ 需配置 | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| 海康威视 | ✅ 支持 | ❌ 不支持 | ⭐⭐ | ⭐⭐⭐ |
| 其他 Linux | ✅ 支持 | ✅ 支持 | ⭐⭐ | ⭐⭐⭐⭐ |

---

## 🎯 推荐部署方案

### 群晖 Synology 用户

**推荐方式：Docker**

```bash
# 1. 安装 Docker 套件
# 2. 创建项目文件夹 /volume1/docker/translator
# 3. 上传代码
# 4. 运行 docker-compose up -d
```

---

### QNAP 用户

**推荐方式：Docker**

```bash
# 1. 安装 Container Station
# 2. 创建容器
# 3. 运行服务
```

---

### 其他 NAS 用户

**推荐方式：Docker**

```bash
# 1. 安装 Docker
# 2. 使用 docker-compose
# 3. 启动服务
```

---

## 🔧 详细部署示例

### 群晖 DSM 7.x 部署

#### 步骤 1：安装 Docker

1. 打开套件中心
2. 搜索 "Docker"
3. 点击安装

#### 步骤 2：创建项目目录

```bash
# SSH 连接到群晖
ssh admin@你的群晖地址

# 创建目录
mkdir -p /volume1/docker/translator
cd /volume1/docker/translator
```

#### 步骤 3：上传代码

```bash
# 在本地电脑
scp -r /path/to/translator/* admin@你的群晖地址:/volume1/docker/translator/
```

#### 步骤 4：创建 Dockerfile

```bash
cat > Dockerfile << 'EOF'
FROM python:3.10-slim

RUN pip install --no-cache-dir \
    flask flask-cors requests langgraph langchain \
    fastapi uvicorn psycopg psycopg-pool

WORKDIR /app
COPY . /app
EXPOSE 5000
CMD ["python", "src/main.py", "-m", "http", "-p", "5000"]
EOF
```

#### 步骤 5：创建 docker-compose.yml

```bash
cat > docker-compose.yml << 'EOF'
version: '3.8'
services:
  translator:
    build: .
    container_name: translator-service
    ports:
      - "5000:5000"
    restart: unless-stopped
    environment:
      - COZE_WORKSPACE_PATH=/app
EOF
```

#### 步骤 6：构建并运行

```bash
# 构建
docker-compose build

# 启动
docker-compose up -d

# 查看日志
docker-compose logs -f translator
```

#### 步骤 7：访问服务

```
http://你的群晖地址:5000
```

---

## 💡 NAS 部署的优势

### 1. **7x24 小时运行**
- NAS 一直开机
- 随时可以使用翻译服务
- 家庭内网访问速度快

### 2. **数据隐私**
- 数据在本地 NAS
- 不经过互联网
- 完全私有

### 3. **多设备共享**
- 家里所有设备都能用
- 电脑、手机、平板
- 不需要每台设备都安装

### 4. **资源利用**
- NAS 性能通常较好
- 不占用电脑资源
- 节能省电

---

## ⚠️ 注意事项

### 1. **资源占用**

| 组件 | CPU 占用 | 内存占用 | 磁盘占用 |
|------|---------|---------|---------|
| Python 服务 | 低 | ~200MB | ~500MB |
| Docker 额外 | 很低 | ~50MB | 很低 |

### 2. **网络访问**

**内网访问**：
```
http://你的NAS地址:5000
```

**外网访问**（需要配置）：
- 端口转发
- 或使用 DDNS
- 或使用 VPN

### 3. **性能考虑**

- NAS CPU 性能：至少 2 核
- NAS 内存：至少 2GB
- 预留资源给 NAS 系统

---

## 🎓 总结

### NAS 部署完全可行！

| NAS 品牌 | 推荐方式 | 难度 | 稳定性 |
|---------|---------|------|--------|
| 群晖 | Docker | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| QNAP | Docker | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| 其他 | Docker | ⭐⭐ | ⭐⭐⭐⭐ |

### 推荐使用 Docker

- ✅ 环境隔离
- ✅ 管理简单
- ✅ 易于维护
- ✅ 资源占用少

---

## 📞 需要帮助？

如果您告诉我：
1. 您的 NAS 品牌
2. 型号
3. 系统版本

我可以提供**针对您 NAS 的详细部署步骤**！🚀
