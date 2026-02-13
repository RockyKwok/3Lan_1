# CORS 问题解决方案 - "Failed to fetch"

## ❌ 问题原因

**"Failed to fetch"** 错误是由于浏览器 CORS（跨域资源共享）策略阻止了前端直接访问后端 API。

### 为什么会出现这个问题？
1. 后端服务运行在 `http://localhost:5000`
2. 前端通过 HTTP 服务器访问，如 `http://localhost:8000`
3. 浏览器认为这是不同的源（不同端口）
4. 后端没有配置 CORS 头，浏览器阻止请求

## ✅ 解决方案

### 方案1：使用代理服务器（推荐）✨

这是最简单、最可靠的解决方案。

#### 步骤：

**1. 启动后端服务**
```bash
cd /workspace/projects
bash scripts/local_run.sh -m http
```

**2. 启动前端代理服务器**
```bash
cd /workspace/projects
bash scripts/start_frontend.sh
```

**3. 打开浏览器访问**
```
http://localhost:8000/assets/translator_proxy.html
```

#### 优点：
- ✅ 无需修改后端代码
- ✅ 自动处理 CORS
- ✅ 一次配置，永久使用
- ✅ 支持所有浏览器

#### 工作原理：
```
浏览器 → 代理服务器(8000) → 后端 API(5000)
              (添加CORS头)
```

---

### 方案2：使用 Nginx 反向代理（适合生产环境）

#### 步骤：

**1. 安装 Nginx**
```bash
# Ubuntu/Debian
sudo apt-get install nginx

# macOS
brew install nginx

# CentOS/RHEL
sudo yum install nginx
```

**2. 配置 Nginx**
编辑 `/etc/nginx/sites-available/translator`：

```nginx
server {
    listen 8080;
    server_name localhost;

    # 前端静态文件
    location / {
        root /workspace/projects;
        index index.html;
    }

    # 反向代理到后端 API
    location /api/ {
        proxy_pass http://localhost:5000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        
        # 添加 CORS 头
        add_header Access-Control-Allow-Origin *;
        add_header Access-Control-Allow-Methods 'GET, POST, OPTIONS';
        add_header Access-Control-Allow-Headers '*';
    }
}
```

**3. 启动 Nginx**
```bash
sudo nginx -t  # 测试配置
sudo nginx     # 启动
```

**4. 修改前端代码**
将 API 地址改为：
```javascript
const API_BASE_URL = '/api';
```

**5. 访问**
```
http://localhost:8080/assets/translator_proxy.html
```

---

### 方案3：禁用浏览器安全检查（仅用于开发）

#### Chrome：
```bash
# macOS
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --disable-web-security \
  --user-data-dir=/tmp/chrome_dev \
  http://localhost:8000/assets/translator.html

# Linux
google-chrome --disable-web-security --user-data-dir=/tmp/chrome_dev

# Windows
"C:\Program Files\Google\Chrome\Application\chrome.exe" \
  --disable-web-security --user-data-dir=C:\chrome_dev
```

#### Firefox：
1. 访问 `about:config`
2. 搜索 `security.fileuri.strict_origin_policy`
3. 设置为 `false`

#### ⚠️ 注意：
- ⚠️ 仅用于开发测试
- ⚠️ 降低浏览器安全性
- ⚠️ 不要用于生产环境

---

### 方案4：使用浏览器扩展

安装 CORS 允许扩展：

**Chrome**：
- "Allow CORS: Access-Control-Allow-Origin"
- "CORS Unblock"

**Firefox**：
- "CORS Everywhere"

使用步骤：
1. 安装扩展
2. 启用扩展
3. 刷新页面

---

### 方案5：使用 Flask 创建本地代理

创建 `simple_proxy.py`：

```python
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)  # 启用 CORS

@app.route('/proxy', methods=['POST'])
def proxy():
    data = request.json
    url = data.get('url')
    
    response = requests.post(
        url,
        json=data.get('body'),
        headers=data.get('headers', {})
    )
    
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(port=8000)
```

安装依赖：
```bash
pip install flask flask-cors requests
```

运行：
```bash
python simple_proxy.py
```

---

## 🎯 推荐方案对比

| 方案 | 难度 | 安全性 | 适用场景 | 推荐度 |
|------|------|--------|----------|--------|
| 代理服务器 | ⭐⭐ | ✅ 高 | 开发/生产 | ⭐⭐⭐⭐⭐ |
| Nginx | ⭐⭐⭐ | ✅ 高 | 生产环境 | ⭐⭐⭐⭐ |
| 禁用浏览器 | ⭐ | ❌ 低 | 仅测试 | ⭐⭐ |
| 浏览器扩展 | ⭐ | ❌ 低 | 仅测试 | ⭐ |
| Flask 代理 | ⭐⭐ | ✅ 高 | 开发 | ⭐⭐⭐ |

## 🚀 快速开始（推荐方案1）

```bash
# 终端1：启动后端
cd /workspace/projects
bash scripts/local_run.sh -m http

# 终端2：启动前端代理
cd /workspace/projects
bash scripts/start_frontend.sh

# 浏览器访问
# http://localhost:8000/assets/translator_proxy.html
```

## 🔍 验证问题已解决

1. 打开浏览器开发者工具（F12）
2. 切换到 Network 标签
3. 点击"开始翻译"按钮
4. 查看 `/proxy` 请求：
   - 状态码应为 `200`
   - 响应应包含翻译结果

## ❓ 常见问题

### Q: 为什么不直接修改后端添加 CORS？
A: 后端代码可能由其他团队维护，修改需要时间和审批。使用代理可以快速解决问题。

### Q: 代理服务器会影响性能吗？
A: 影响很小，因为代理只是在本地转发请求，延迟可以忽略不计。

### Q: 生产环境应该用什么方案？
A: 推荐使用 Nginx 反向代理（方案2），它更稳定、更安全。

### Q: 代理服务器支持所有 HTTP 方法吗？
A: 支持 GET、POST、PUT、DELETE 等。

## 📞 获取帮助

如果问题仍未解决，请提供：
1. 浏览器控制台的完整错误信息
2. Network 标签中请求/响应的详情
3. 使用的具体方案
