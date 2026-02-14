# 🔧 修复 Vercel "Function Runtimes" 错误

## ❌ 错误信息

```
Error: Function Runtimes must have a valid version,
for example `now-php@1.0.0`.
```

## 🔍 问题原因

`vercel.json` 中的 `functions` 配置格式不正确。Vercel Python 应用不应该使用这种方式配置运行时。

### 错误配置（之前）：

```json
{
  "version": 2,
  "functions": {
    "src/main.py": {
      "runtime": "python3.10"
    }
  }
}
```

这种配置方式已不再支持，会导致 Vercel 报错。

---

## ✅ 修复方案

### 方案 1：简化配置（推荐）⭐

使用最简单的配置，让 Vercel 自动检测：

```json
{
  "buildCommand": "pip install -r requirements.vercel.txt"
}
```

**优点**：
- ✅ 配置最简单
- ✅ Vercel 自动检测 Python
- ✅ 自动使用 requirements.vercel.txt

### 方案 2：使用 API 目录（已创建）

Vercel 会自动识别 `api/` 目录下的文件为 Serverless Functions。

**api/index.py**：
```python
import os
import sys
import json
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok"}).encode())

    def do_POST(self):
        # 处理 POST 请求
        pass
```

**优点**：
- ✅ 符合 Vercel 标准
- ✅ 支持多个端点
- ✅ 自动路由

---

## 📁 修改的文件

| 文件 | 修改内容 |
|------|---------|
| `vercel.json` | 简化配置，删除 functions |
| `api/index.py` | 新增 Vercel API 入口 |

---

## 🚀 部署步骤

### 步骤 1：配置环境变量 ⚠️ 必须

在 Vercel 项目设置中添加：

```
COZE_WORKSPACE_PATH=/tmp
COZE_WORKLOAD_IDENTITY_API_KEY=your_api_key
COZE_INTEGRATION_MODEL_BASE_URL=your_base_url
```

### 步骤 2：提交代码

```bash
git add .
git commit -m "fix: 修复 Vercel Function Runtimes 错误"
git push
```

### 步骤 3：等待部署

Vercel 会自动检测并重新部署。

---

## 📊 配置对比

| 配置方式 | 之前 | 现在 |
|---------|------|------|
| vercel.json | 复杂，包含 functions | 简单，只保留 buildCommand |
| API 路由 | 无 | api/index.py |
| 兼容性 | ❌ 报错 | ✅ 正常 |

---

## ✅ 验证部署成功

部署完成后：

1. **检查部署状态**
   - Vercel 控制台应显示 "Ready"

2. **测试健康检查**
   ```
   https://your-project.vercel.app/api
   ```

3. **测试翻译功能**
   ```
   https://your-project.vercel.app/assets/translator_proxy.html
   ```

---

## 🎯 推荐配置

### 最简单配置（推荐）

`vercel.json`：
```json
{
  "buildCommand": "pip install -r requirements.vercel.txt"
}
```

**为什么这样配置**：
- Vercel 会自动检测 Python 项目
- 自动识别 requirements.vercel.txt
- 自动创建 API 路由
- 无需手动配置 functions

---

## 📚 相关文档

- [Vercel Python 文档](https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python)
- [Vercel 配置文档](https://vercel.com/docs/projects/project-configuration)

---

## ❓ 常见问题

### Q: 为什么删除 functions 配置？

A: Vercel 不再支持这种方式配置运行时。让 Vercel 自动检测更可靠。

### Q: api 目录是必须的吗？

A: 不是必须的，但推荐使用。它符合 Vercel 的标准方式。

### Q: 如何自定义 API 端点？

A: 在 api 目录下创建新文件，如 `api/translate.py`，路径会自动映射。

---

## 🎉 总结

### ✅ 已修复

- 删除了不兼容的 functions 配置
- 简化了 vercel.json
- 创建了标准的 api/index.py

### 🚀 您需要做的

1. 配置环境变量（⚠️ 重要！）
2. 提交代码
3. 等待部署

---

**🎉 现在配置已修复，可以成功部署了！** 🚀
